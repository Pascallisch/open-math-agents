"""Exact excess-two search. A single outside prime, no exponent cutoff."""
from functools import lru_cache
from collections import Counter
from fractions import Fraction
from math import isqrt, prod
import json, sys

@lru_cache(None)
def prime(n):
    if n < 2 or n%2 == 0:
        return n==2
    return all(n%d for d in range(3,isqrt(n)+1,2))

def scan(cap,bound, target=2):
    assert target==2 or (target==74 and cap==5)
    base=tuple(p for p in range(3,cap+1,2) if prime(p))
    sup=prod(Fraction(p,p-1) for p in base)
    stats=Counter();hits=[]
    def fixed(n,sigma,top,active,required,forbidden):
        stats['fixed boxes']+=1
        if required&forbidden or top<=2: return
        if sigma>=2*n:
            if sigma==2*n+target:
                hits.append(n)
            # For a nontrivial prime extension, a positive excess increases by at
            # least factor 3. A perfect divisor makes every multiple semiperfect.
            return
        assert active
        v,p=min(active)
        rest=tuple(z for z in active if z[1]!=p)
        block=(v-1)//(p-1)
        if not(any(block%j==0 for j in required)):
            banned=forbidden|{j for _,j in rest if block%j==0}
            fixed(n,sigma,top*Fraction(v-1,v),rest,required,banned)
        if p not in forbidden:
            fixed(n*p,(sigma//block)*(p*block+1),top,rest+((v*p,p),),required|{p},forbidden)
    def panels(n,sigma,top,active,required,forbidden,start,end):
        stats['interval boxes']+=1
        if start>=end or required&forbidden or sigma>=2*n:return
        deficiency=2*n-sigma
        start=max(start,-((target-sigma)//deficiency))
        if top<2:
            upper=2/(2-top)
            end=min(end,-((-upper.numerator)//upper.denominator))
        if start>=end:
            return
        # Prime bounds are passed as a half-open integer interval.
        small,big=start,end-1
        if top*small<=2*(small-1):return
        if sigma-(2*n-sigma)*big>target:return
        if not active:
            d=2*n-sigma
            first=max(start,-((target-sigma)//d))
            last=min(big,(2*n-1)//d)
            for q in range(first,last+1):
                if prime(q):
                    fixed(n*q,sigma*(q+1),top*Fraction(q,q-1),
                          ((q*q,q),),required|{q},forbidden)
            return
        if end-start<=9:
            for q in range(start,end):
                if prime(q):
                    fixed(n*q,sigma*(q+1),top*Fraction(q,q-1),
                          active+((q*q,q),),required|{q},forbidden)
            return
        v,p=min(active)
        rest=tuple(z for z in active if z[1]!=p)
        block=(v-1)//(p-1)
        if not any(block%j==0 for j in required):
            banned=forbidden|{j for _,j in rest if block%j==0}
            panels(n,sigma,top*Fraction(v-1,v),rest,required,banned,start,end)
        if p not in forbidden:
            panels(n*p,(sigma//block)*(p*block+1),top,rest+((v*p,p),),required|{p},forbidden,start,end)
    panels(1,1,sup,tuple((p,p) for p in base),set(),set(),cap+1,bound+1)
    print(json.dumps(dict(cap=cap,outside_prime_upper_bound=bound,stats=stats,hits=hits)),flush=True)

if __name__=='__main__':
    scan(int(sys.argv[1]),int(sys.argv[2]),74 if '--control' in sys.argv else 2)
