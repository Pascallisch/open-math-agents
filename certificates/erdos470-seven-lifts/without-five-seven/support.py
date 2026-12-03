"""Ordered prime support and cofactor bounds, using exact abundancy ratios."""
from functools import cache
from fractions import Fraction
from math import isqrt, prod


@cache
def prime(p):
    return p >= 2 and all(p % q for q in range(2,isqrt(p)+1))


@cache
def next_prime(p):
    p += 2
    while not prime(p): p += 2
    return p


@cache
def block(p,e):
    n = p**e
    return n,(n*p-1)//(p-1)


def deficient_ceiling(ps):
    """Supremum bound over deficient corners, assuming shorter nondeficient divisors are covered."""
    best = Fraction(0)
    def visit(lo,free):
        nonlocal best
        vals = [block(p,e) for p,e in zip(ps,lo)]
        if prod(s for _,s in vals) >= 2*prod(n for n,_ in vals):
            return
        num=prod(p if i in free else s for i,(p,(_,s)) in enumerate(zip(ps,vals)))
        den=prod(p-1 if i in free else n for i,(p,(n,_)) in enumerate(zip(ps,vals)))
        if num<2*den:
            best=max(best,Fraction(num,den))
            return
        j=min(free,key=lambda i:ps[i]**(lo[i]+1))
        inc=list(lo);inc[j]+=1
        visit(inc,free)
        visit(lo,free-{j})
    visit([1]*len(ps),set(range(len(ps))))
    return best


def last_cap(ratio,remaining):
    """Return the largest integer x with U*(x/(x-1))**remaining > 2."""
    if remaining==1:return (2*ratio.denominator-1)//(2*ratio.denominator-ratio.numerator)
    def can(q):return ratio.numerator*q**remaining>2*ratio.denominator*(q-1)**remaining
    lo,hi=1,2
    while can(hi):lo,hi=hi,2*hi
    while hi>lo+1:
        mid=(lo+hi)//2
        if can(mid):lo=mid
        else:hi=mid
    return lo


def five_prefixes():
    ps=(3,11,13)
    # The four remaining distinct bases achieve their largest ratios at the least permissible primes.
    found={}
    def visit(factors):
        if len(factors)==5:
            bound=last_cap(deficient_ceiling(factors),2)
            if bound>factors[-1]+1:found[factors]=bound
            return
        u=Fraction(prod(factors),prod(p-1 for p in factors))
        q=next_prime(factors[-1])
        left=7-len(factors)
        while u.numerator*q**left>2*u.denominator*(q-1)**left:
            visit(factors+(q,));q=next_prime(q)
    visit(ps)
    return found
