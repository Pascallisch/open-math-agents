"""Replay negative Bennett--Ghadermarzi tables with the divisor sum on the cube side."""
from functools import cache
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
import re
import runpy
import subprocess
import sys
from urllib.parse import quote
from urllib.request import urlopen

base = runpy.run_path(str(Path(__file__).with_name('mordell-output.py')))
factor = base['factor']
POINTS = base['POINTS']
HEADERS = re.compile(r'(?m)^\s*(-\d+)\s+(\d+)\s+(?=\[)')


@cache
def choices(h):
    options = [(1,1)]
    for p,e in factor(h).items():
        options = [(s*p**v,G*p**w) for s,G in options for v in (0,1)
                   for w in range(1+min(e,2)) if v+w<=e]
    return options


@cache
def sigma_square(a, v):
    f = {p:2*e for p,e in factor(v).items()}
    for p,e in factor(a).items():
        f[p] = f.get(p,0)+e
    return prod((p**(e+1)-1)//(p-1) for p,e in f.items())


def main(prefix):
    found=[]
    rows=points=candidates=abundant=high=0
    last=0
    for i in range(1,11):
        pdf=Path(f'{prefix}-n{i}.pdf')
        if not pdf.exists():
            name=base['pdf_name'](i).replace('n.pdf','.pdf')
            with urlopen(base['ROOT']+quote(name,safe='-'),timeout=60) as src:
                pdf.write_bytes(src.read())
        digest=sha256(pdf.read_bytes()).hexdigest()
        data=subprocess.check_output(['pdftotext','-layout',str(pdf),'-']).decode()
        parts=HEADERS.split(data.replace('\f','\n'))
        assert not parts[0].strip() and len(parts)%3==1
        for ks,ns,point_text in zip(parts[1::3],parts[2::3],parts[3::3]):
            k,n=-int(ks),int(ns)
            assert last<k and (i-1)*10**6<k<=i*10**6
            last=k
            pairs=[(int(x),int(y)) for x,y in POINTS.findall(point_text)]
            assert len(set(pairs))==len(pairs)==n and not POINTS.sub('',point_text).strip()
            assert all(y*y==x*x*x-k for x,y in pairs)
            assert set(pairs)=={(x,-y) for x,y in pairs}
            rows+=1
            points+=n
            for x,y in pairs:
                if x<=0 or y<=0:continue
                for s,G in choices(gcd(x,k)):
                    if k%(s**3*G**2) or y%(s*s*G):continue
                    u=x//(s*G); v=y//(s*s*G)
                    if not v%2:continue
                    if s==2:
                        if not (G*u)%2:continue
                        g,a=1,1
                    elif s%2 and s>1:
                        g,a=2,s
                    else:continue
                    N=a*v*v
                    candidates+=1
                    high+=N>=10**21
                    value=sigma_square(a,v)
                    abundant+=value>2*N
                    if value==g*G*u**3:
                        E=value-2*N
                        assert E>0 and E//g*s**3*G**2==k
                        found.append((N,E,g,G,s,k))
        print(i,digest,rows,points,candidates,abundant,high,len(found),flush=True)
    assert len(found)==len(set(row[0] for row in found))
    print('exact hits (N,E,g,G,s,|k|)',sorted(found))


if __name__=='__main__':
    main(sys.argv[1])
