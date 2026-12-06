"""Rational-cutoff replay, different pruning and one-sided primality screen."""
from math import prod
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
from pathlib import Path
import runpy,sys

g=runpy.run_path(str(Path(__file__).with_name('early-failure-sieve.py')))
P,profiles=g['P'],g['profiles'];possible_last=g['possible_last'];Cceil=g['ceil']

@lru_cache(None)
def smooth_potential(maximum):
    if maximum<=5000:return ()
    out=[]
    v=2
    while v<=maximum+1:
        z=v
        while z<=maximum+1:
            p=z-1
            if p>5000 and p%3 and pow(5,p-1,p)==1:out.append(p)
            z*=3
        v*=2
    return tuple(sorted(out))

for t in range(3,int(sys.argv[1])+1):
    counts=Counter();hits=[]
    for mask,(ell,D,holes,n) in profiles.items():
        c=F(1500*D,499)
        ps=[p for j,p in enumerate(P) if int(mask)>>j&1]
        def visit(h,s,p,missing):
            counts[t-missing]+=1
            if missing==1:
                hits.extend(possible_last(h,s,p,c,counts));return
            D0=2*h-s
            U=(p+1)**missing
            assert F(D0,2)*U>c*((h*U+1).bit_length()+2)
            assert F(D0,2)>2*c/U
            maximum=Cceil(missing+F(2*missing*s,D0))-1
            for q in smooth_potential(maximum):
                if q>p and D0*q>s:visit(h*q,s*(q+1),q,missing-1)
        visit(prod(ps),prod(p+1 for p in ps),5000,t)
    print(t, sorted(counts.items(),key=lambda row:str(row[0])),len(hits),hits[:10],flush=True)
    assert not hits
