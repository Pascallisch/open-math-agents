"""Exact one-prime-power local-state cover of inherited smooth boxes."""
from pathlib import Path
import ast
import re
import sys

def boxes():
    for line in Path(sys.argv[1]).read_text().splitlines():
        if not line.strip():
            continue
        if line.startswith("Excess"):
            E = int(line.split()[1][:-1])
            i = 0
            continue
        fixed, tails = map(ast.literal_eval, re.findall(r"\[.*?\]", line))
        i += 1
        yield E, i, fixed, tails

def mul(a, b, m):
    return {(x*u % m, s*v % m) for x,s in a for u,v in b}
from math import gcd,prod
from functools import lru_cache
@lru_cache(None)
def cycle(r,m,first,phase):
    z=pow(r,first,m)
    s=sum(pow(r,i,m) for i in range(first+1))%m
    a=first%2
    seen=set()
    while (z,s,a) not in seen:
        seen.add((z,s,a))
        z=z*r%m
        s=(s+z)%m
        a^=1
    return frozenset((z,s) for z,s,a in seen if phase is None or a==phase)
@lru_cache(None)
def exterior(m,l,c,a):
    return frozenset().union(*(cycle(z,m,1,a) for z in range(c,m,l) if gcd(z,m)==1))
@lru_cache(None)
def pair(m,l,c,a,d,b):
    return mul(exterior(m,l,c,a),exterior(m,l,d,b),m)
def expo(r,x):
    n=0
    while x>1:
        assert x%r==0
        n+=1;x//=r
    return n
def go():
    for E,i,F,T in boxes():
        if i<=2 and E in (6,18):continue # closed six-prime support
        l=5 if E==10 else 3
        k=2 if E==18 else 1
        m=l**(k+2)
        support={r for r,x in F+T if x>1}
        forbid=lambda r: any((r+1)%t==0 and E%t for t in support)
        if any(expo(r,x)%2 and forbid(r) for r,x in F):
            print('already excluded by earlier gcd',E,i)
            continue
        n=prod(x for r,x in F)%m
        s=prod((r*x-1)//(r-1) for r,x in F)%m
        core={(n,s)}
        for r,x in T:
            core=mul(core,cycle(r%m,m,expo(r,x),0 if forbid(r) else None),m)
        passes=[]
        for a,b in [(1,1),(1,0)]:
            tested=[]
            for c in range(1,l):
                for d in range(1,l):
                    states=pair(m,l,c,a,d,b)
                    if any((s*S-2*n*N-E)%m==0 for n,s in core for N,S in states):
                        tested.append((c,d))
            passes.append(tested)
        print(E,i,l,','.join(map(str,sorted(support))),*passes)
if __name__=='__main__':go()
