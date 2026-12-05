"""Compare both exhaustive scans by cross-multiplication and replay all late returns in PARI."""
import argparse
import hashlib
import json
from math import prod
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
from cofactor_stationary_edge_quotas import V,Y,K,X,primes


def digest(rows):
    return hashlib.sha256(json.dumps(sorted(rows),separators=(',',':')).encode()).hexdigest()


def exact_square(rows,palette):
    passing=set()
    for i,a,j,b in rows:
        assert a>=3 and b>=3 and j>=i+a+2
        q=palette[i:i+a]+palette[j:j+b]
        assert len(q)==a+b
        p=prod(q)
        if K*p<=X*prod(x-1 for x in q):
            continue
        if K*prod(x*x+x+1 for x in q)<X*p*p:
            passing.add((i,a,j,b))
    return passing


def main():
    p=argparse.ArgumentParser();p.add_argument('--gp',default='gp')
    p.add_argument('--pari-output',type=Path,
            default=Path(__file__).with_name('cofactor-stationary-two-runs-pari.txt'))
    a=p.parse_args();here=Path(__file__).parent
    forward=json.loads((here/'cofactor-stationary-two-runs.json').read_text())
    raw_fwd={tuple(z[:4]) for z in forward['uniform_only']+forward['hits']}
    assert len(raw_fwd)==forward['uniform_near']
    lines=(here/'cofactor-stationary-two-runs-replay.txt').read_text().splitlines()
    raw_rev={tuple(map(int,row.split())) for row in lines[:-1]}
    tag,cells,supports,count=lines[-1].split()
    assert tag=='totals' and int(cells)==forward['length_pairs']
    assert int(supports)==forward['support_count'] and int(count)==len(raw_rev)
    palette=primes(V+1,Y)
    fwd=exact_square(raw_fwd,palette);rev=exact_square(raw_rev,palette)
    assert fwd==rev
    gp_source=(here/'cofactor_stationary_two_runs_verify.gp').read_text()
    with TemporaryDirectory() as tmp:
        input_file=Path(tmp)/'direct.gp'
        input_file.write_text('INPUT='+json.dumps(sorted(raw_fwd))+';\n'+gp_source)
        cmd=subprocess.run([a.gp,'-fq','-s','150000000',str(input_file)],check=True,
                           capture_output=True,text=True)
    assert '***' not in cmd.stderr,cmd.stderr
    a.pari_output.write_text(cmd.stdout)
    classified={};totals=[];seen=0
    for s in cmd.stdout.splitlines():
        if s.startswith('square '):
            z,code=s.removeprefix('square ').rsplit(' ',1)
            classified[tuple(json.loads(z))]=int(code)
        else:
            m=re.fullmatch(r'totals (\[[^\]]*\]) distinct cubic classifications (\d+)',s)
            assert m,s
            totals=json.loads(m[1]);seen=int(m[2])
    assert set(classified)==fwd and totals[3]==0
    assert sum(totals)==len(raw_fwd) and sum(totals[1:])==len(fwd)
    gap=max(y-x for x,y in zip(palette,palette[1:]))
    endpoints=[[x,y] for x,y in zip(palette,palette[1:]) if y-x==gap]
    print(json.dumps(dict(supports=int(supports),length_pairs=int(cells),
             forward_wide=len(raw_fwd),reverse_wide=len(raw_rev),exact_square=len(fwd),
             exact_square_sha256=digest(fwd),pari_classes=totals,distinct_cubic_inputs=seen,
             largest_prime_gap=gap,attained=endpoints),indent=2))


if __name__=='__main__':main()
