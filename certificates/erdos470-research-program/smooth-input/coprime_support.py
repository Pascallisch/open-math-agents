"""Independent exact replay by fixed radical and admissible exponent progressions."""
from fractions import Fraction
from functools import lru_cache
from math import prod, isqrt
from itertools import combinations
import sys

def solve(limit):
    ps=tuple(p for p in range(3,limit+1,2) if all(p%d for d in range(2,isqrt(p)+1)))
    best=Fraction(1)
    nodes=0
    radicals=0
    @lru_cache(None)
    def order(p,q):
        if p%q==1: return q
        e=1; z=p%q
        while z!=1:
            e+=1;z=z*p%q
        return e
    def visit(s, rad, bases):
        nonlocal best,nodes
        # Every chosen exponent is already admissible on this fixed radical.
        nodes+=1
        if s>=2 or rad<=best:
            return
        if rad<2:
            best=rad
            return
        assert bases
        last,i,e,restrictions=min(bases)
        p=ps[i]
        rest=tuple(t for t in bases if t[1]!=i)
        # All subsequent exponents are covered by exact followed by next admissible.
        visit(s,rad*Fraction(last-1,last),rest)
        next_e=e+1
        while any((next_e+1)%d==0 for d in restrictions):
            next_e+=1
        new=p**(next_e+1)
        visit(s*Fraction((new-1)*last,(last-1)*new),rad,rest+((new,i,next_e,restrictions),))
    for k in range(len(ps),0,-1):
        for support in combinations(range(len(ps)),k):
            rad=prod(Fraction(ps[i],ps[i]-1) for i in support)
            if rad<=best:
                continue
            bases=[]
            s=Fraction(1)
            for i in support:
                p=ps[i]
                d=tuple(sorted({order(p,ps[j]) for j in support if j!=i}))
                e=1
                while any((e+1)%m==0 for m in d):
                    e+=1
                v=p**(e+1)
                s*=Fraction(v-1,(p-1)*p**e)
                bases.append((v,i,e,d))
            radicals+=1
            visit(s,rad,tuple(bases))
    print(limit, best,'exterior coefficient',2/(2-best),'radicals explored',radicals,'nodes',nodes, flush=True)

if __name__=='__main__':
    for k in map(int,sys.argv[1:]):
        solve(k)
