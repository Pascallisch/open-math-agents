"""Finite independent checks for the menu count, not for the sieve."""
from functools import lru_cache
from math import isqrt, prod


@lru_cache(None)
def partitions(n, least=1):
    if n == 0:
        return ((),)
    return tuple((b,)+tail for b in range(least,n+1)
                 for tail in partitions(n-b, b))


def pattern_check(limit):
    checked=0
    for r in range(1,limit+1):
        min_multiplicity = min_distinct = 2**(r+1)
        for s in range(r):
            for b in partitions(r-s):
                # Enumerate possible exponents at 5, 7 only. Count free
                # choices recursively over the remaining coordinates.
                for e in range(s+1):
                    f=s-e
                    free=1
                    for h in b:
                        free+=h*free
                    m=(e+1)*(f+1)*free-e*f*free-1
                    checked+=1
                    price=min(b)*m
                    assert price>=2*r-1
                    min_multiplicity=min(min_multiplicity,price)
                    if e<=1 and f<=1 and max(b)==1:
                        min_distinct=min(min_distinct,m)
        assert min_multiplicity==2*r-1
        assert min_distinct==(2*r-1 if r<=2 else (3*2**(r-2)-1))
    return checked


def actual_divisor_check(limit):
    literal=[0]*(limit+1)
    for d in range(3,limit+1,2):
        if d%35:
            for n in range(d,limit+1,2*d):
                literal[n]+=1
    factor=list(range(limit+1))
    for p in range(3,isqrt(limit)+1,2):
        if factor[p]==p:
            for n in range(p*p,limit+1,2*p):
                if factor[n]==n:
                    factor[n]=p
    for n in range(3,limit+1,2):
        m=n
        powers={}
        while m>1:
            p=factor[m]
            powers[p]=powers.get(p,0)+1
            m//=p
        s=powers.pop(5,0)+powers.pop(7,0)
        assert literal[n]==(s+1)*prod(1+b for b in powers.values())-1
    return (limit-1)//2


if __name__=='__main__':
    print(f'{pattern_check(27)} normalized variable patterns with both exact sharp thresholds through r=27')
    print(f'{actual_divisor_check(160000)} odd integer menus checked independently by literal divisor accumulation')
