"""Test the first possible cofactor rank in each branch of the excess-30 cancellation curve."""
import argparse
import json
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import gcd,prod
from sympy import primerange


@cache
def geom(p,e):
    return (p**(e+1)-1)//(p-1)


@cache
def abundancy(p,e):
    return F(geom(p,e),p**e)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--without-eleven",action="store_true")
    args=parser.parse_args()
    absent=args.without_eleven
    lower=8253345153679793664879 if absent else 13759830379436691
    minimum_rank=15 if absent else 12
    blocked={5,7,13,17,29,11 if absent else 19}
    pool=[p for p in primerange(10,1000) if p not in blocked]
    base=(3,) if absent else (3,11)
    count=minimum_rank-len(base)
    base_sat=F(13,9) * (1 if absent else F(11,10))
    pool=[p for p in pool if p>base[-1]]
    prior=base_sat*prod(F(p,p-1) for p in pool[:count-1])
    cut=2-F(8,lower**2)
    endpoint=int(cut/(cut-prior))
    assert endpoint<1000
    pool=[p for p in pool if p<=endpoint]
    factors=[F(p,p-1) for p in pool]
    stats=Counter()
    solutions=[]
    @cache
    def tail(i,r):
        return prod(factors[i:i+r])
    def test(P):
        stats["supports"]+=1
        rad=prod(P)
        for q in P:
            if q%12!=1 or gcd(q+1,rad)>1:continue
            stats["Euler assignments"]+=1
            def allowed(p,e):
                step=4 if p==q else 2
                while gcd(geom(p,e),rad)>1:e+=step
                return e
            E=tuple(2 if p==3 else allowed(p,1 if p==q else 2) for p in P)
            def visit(E,fixed):
                stats["exponent boxes"]+=1
                low=prod(abundancy(p,e) for p,e in zip(P,E))
                high=prod(abundancy(p,e) if fixed>>i&1 else F(p,p-1) for i,(p,e) in enumerate(zip(P,E)))
                if low>=2 or high<cut:return
                n=prod(p**e for p,e in zip(P,E))
                if high<2-F(8,n):return
                if fixed==(1<<len(P))-1:
                    if low==2-F(8,n):solutions.append([P,E,n])
                    return
                i=min((p**(e+1),i) for i,(p,e) in enumerate(zip(P,E)) if not fixed>>i&1)[1]
                visit(E,fixed|1<<i)
                p=P[i]
                e=allowed(p,E[i]+(4 if p==q else 2))
                visit(E[:i]+(e,)+E[i+1:],fixed)
            visit(E,1)
    def visit(start,remaining,sat,P):
        if not remaining:
            test(P)
            return
        for i in range(start,len(pool)-remaining+1):
            if sat*tail(i,remaining)<cut:break
            visit(i+1,remaining-1,sat*factors[i],P+(pool[i],))
    visit(0,count,base_sat,base)
    print(json.dumps(dict(eleven_absent=absent,rank=minimum_rank,last_prime_bound=endpoint,
                          prior_upper=[prior.numerator,prior.denominator],counts=stats,solutions=solutions),
                     separators=(",",":")))


if __name__=="__main__":
    main()
