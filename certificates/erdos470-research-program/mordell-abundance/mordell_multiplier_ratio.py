"""Independent all-integer-multiplier check on signed Bennett–Ghadermarzi rows.

Use the supplied pdftotext extractions PREFIX-p1.txt..PREFIX-n10.txt.
Every positive coordinate root yields its reduced abundancy ratio B/A.
The freedom in the unknown integer is exactly N=A*j with j|g.
"""
import argparse
import re
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
from sympy import factorint, isprime

@lru_cache(maxsize=40000)
def factors(n):
    f=tuple((int(p),int(e)) for p,e in factorint(n).items())
    assert prod(p**e for p,e in f)==n
    assert all(p<2**64 and isprime(p) for p,e in f)
    return f

@lru_cache(maxsize=20000)
def divs(g):
    ret=[1]
    for p,e in factors(g):
        ret=[v*p**i for v in ret for i in range(e+1)]
    return tuple(ret)

@lru_cache(maxsize=30000)
def odd_upper(root):
    f=factors(root)
    return prod(p for p,e in f if p>2),prod(p-1 for p,e in f if p>2)

def examine(x,y,sg,k,counts,hits):
    root,power=(x,3) if sg==1 else (y,2)
    C=root**power
    S=2*(y*y if sg==1 else x**3)
    g=gcd(C,S);A=C//g;B=S//g
    assert B>2*A and g<=2*k and (2*k)%g==0
    counts['positive pairs']+=1
    if A%2==0:return
    counts['odd denominator']+=1
    js=divs(g)
    counts['odd candidate multipliers']+=sum(j%2 for j in js)
    num,den=odd_upper(root)
    if num*A<=den*B:return
    f0=dict(factors(root))
    for j in js:
        if j%2==0:continue
        N=A*j;F=g//j
        # N|root^power. Exact valuations need only the primes of root.
        n=N;sigma=1
        for p in f0:
            pp=p
            while n%p==0:
                n//=p;pp*=p
            sigma*=(pp-1)//(p-1)
        assert n==1
        counts['exact sigma after saturated bound']+=1
        if sigma>2*N:counts['actually abundant among divided']+=1
        if sigma==B*j:
            assert F*N==C and F*sigma==S and F*(sigma-2*N)==2*k
            hits.append((sg,k,x,y,N,sigma-2*N,F))

def process(prefix,sg,part):
    f=Path(f"{prefix}-{'p' if sg==1 else 'n'}{part}.txt")
    data=f.read_bytes()
    # Flat integer token grammar handles tabular continuations and page breaks.
    assert re.fullmatch(rb'[\s\d\[\],-]+',data)
    it=(int(m.group()) for m in re.finditer(rb'-?\d+',data))
    counts=Counter();hits=[];last=(part-1)*10**6
    for val in it:
        k=val*sg; assert last<k<=part*10**6;last=k
        m=next(it);pts=[(next(it),next(it)) for _ in range(m)]
        assert len(set(pts))==m and {(x,-y) for x,y in pts}==set(pts)
        counts['curves']+=1;counts['all points']+=m
        for x,y in pts:
            assert y*y-x**3==val
            if x>0 and y>0:examine(x,y,sg,k,counts,hits)
    return counts,hits,sha256(data).hexdigest()

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('prefix');p.add_argument('sign',type=int,choices=[-1,1])
    a=p.parse_args();total=Counter();hits=[]
    for i in range(1,11):
        c,h,d=process(a.prefix,a.sign,i);total+=c;hits+=h
        print(i,d,'curves',c['curves'],'points',c['all points'],'current hits',len(h),flush=True)
    print('total',dict(total));print('hits',sorted(hits))
