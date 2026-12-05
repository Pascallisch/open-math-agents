"""Independent vectorized missing-prime join and exact checks of its full candidate list."""
import argparse
from bisect import bisect_left
from hashlib import sha256
from itertools import accumulate
import json
from math import comb,prod
from pathlib import Path
import re
from subprocess import run
from tempfile import TemporaryDirectory
import numpy as np
from cofactor_stationary_edge_quotas import V,Y,X,K,primes


SCALE=10**25


def search(h,ps,weights,prefix,target=None,ranks=range(410,819)):
    u=2*K+1
    t=sum(2*SCALE//(j*u**j) for j in (1,3,5)) if target is None else target
    near=[];parents=[]
    for k in ranks:
        span=k+h;n=len(ps);lo=t-3*k-2;hi=t+4+k*(SCALE//V**3+2)
        assert 2*SCALE//Y**2-1>hi-lo
        total=lambda i:prefix[i+span]-prefix[i]
        first=bisect_left(range(n-span+1),True,key=lambda i:
             total(i)-sum(weights[i+1:i+h+1])<=hi)
        stop=bisect_left(range(n-span+1),True,lo=first,key=lambda i:
             total(i)-sum(weights[i+span-1-h:i+span-1])<lo)
        if first==stop:continue
        inner=span-2
        if h==2:
            left=np.arange(inner-1);right=left
        else:
            left,right=np.triu_indices(inner,k=1)
        for i in range(first,stop):
            parents.append([k,i]); last=weights[i+span-2]
            w=np.array([p-last for p in weights[i+1:i+span-1]],dtype=np.int64)
            dlo=total(i)-hi-h*last;dhi=total(i)-lo-h*last
            partial=w[left] if h==2 else w[left]+w[right]
            at=np.searchsorted(-w,partial-dlo,side='right')-1
            valid=(at>right)&(partial+w[at]<=dhi)
            for j in np.flatnonzero(valid):
                hole=[int(left[j])+1]
                if h==3:hole.append(int(right[j])+1)
                hole.append(int(at[j])+1)
                near.append((i,k,h,*hole))
    return near,parents


def exact_square(rows,ps):
    out=set()
    for row in rows:
        start,k,h,*holes=row
        chosen=[p for index,p in enumerate(ps[start:start+k+h]) if index not in holes]
        assert len(chosen)==k and sorted(holes)==holes and holes[0]>0 and holes[-1]<k+h-1
        r=prod(chosen)
        if K*r > X*prod(p-1 for p in chosen) and K*prod(p*p+p+1 for p in chosen)<X*r*r:
            out.add(tuple(row))
    return out


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--gp',default='gp');args=parser.parse_args()
    here=Path(__file__).parent;palette=primes(V+1,Y)
    w=[2*SCALE//(2*p-1)+2*SCALE//(3*(2*p-1)**3) for p in palette]
    prefix=list(accumulate(w,initial=0));result={};all_input=[];confirmed_square=set()
    for h,title in ((2,'two'),(3,'three')):
        src=(here/f'cofactor-stationary-internal-{title}.txt').read_text().splitlines()
        fwd=[tuple(map(int,z.split()[1:-1])) for z in src[:-1]]
        tag,hh,ka,kb,entire,parents0,near0=src[-1].split()
        assert (tag,int(hh),int(ka),int(kb))==('totals',h,410,818)
        sizes=[sum((len(palette)-k-h+1)*comb(h-1,c-1)*comb(k-1,c) for k in range(410,819))
               for c in range(1,h+1)]
        assert sum(sizes)==int(entire) and int(near0)==len(fwd)
        rev,parents=search(h,palette,w,prefix)
        assert set(fwd)==set(rev)
        fs=exact_square(fwd,palette);rs=exact_square(rev,palette);assert fs==rs
        confirmed_square|=fs
        all_input+=fwd
        result[h]=dict(runs_counts={c+2:x for c,x in enumerate(sizes)},total=sum(sizes),
                        forward_parents=int(parents0),reverse_parents=len(parents),
                        forward_near=len(fwd),reverse_near=len(rev),true_square=len(fs),
                        raw_support_sha256=sha256(json.dumps(sorted(rev),separators=(',',':')).encode()).hexdigest())
    with TemporaryDirectory() as tmp:
        src=Path(tmp)/'holes.gp'
        src.write_text('INPUT='+json.dumps(all_input)+';\n'+(here/'cofactor_stationary_two_runs_verify.gp').read_text())
        proc=run([args.gp,'-fq','-s','150000000',str(src)],check=True,capture_output=True,text=True)
    assert '***' not in proc.stderr,proc.stderr
    (here/'cofactor-stationary-internal-pari.txt').write_text(proc.stdout)
    classified={}
    for line in proc.stdout.splitlines():
        if line.startswith('square '):
            data,status=line.removeprefix('square ').rsplit(' ',1)
            classified[tuple(json.loads(data))]=int(status)
        else:
            m=re.fullmatch(r'totals (\[[^\]]*\]) distinct cubic classifications (\d+)',line)
            assert m,line
            result['pari_classes']=json.loads(m[1]);result['distinct_cubic']=int(m[2])
    assert set(classified)==confirmed_square and result['pari_classes'][3]==0
    for h in (2,3):
        result[h]['minimum_above']=sum(v==1 for z,v in classified.items() if z[2]==h)
        result[h]['empty_square_counts']=sum(v==2 for z,v in classified.items() if z[2]==h)
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
