"""Rebuild the squarefree exterior prime prefixes from Claude Duet's checkpoint 8."""
from functools import cache
from math import isqrt

SIGMA={315:624,1155:2304,1365:2688}


@cache
def primes(low, high):
    return tuple(q for q in range(low,high) if q>=2 and all(q%j for j in range(2,isqrt(q)+1)))


def generate(c, qwidth, width):
    S=SIGMA[c]
    s=S-c
    for q in primes(s-4,s+qwidth):
        if c%q==0:
            continue
        tail=tuple(p for p in primes(q+1,q+width) if c%p)
        def walk(n, sigma, factors, i):
            if sigma>2*n:
                yield n,sigma-2*n,factors
                return
            remaining=4-len(factors)
            if remaining==0:
                return
            for j in range(i,len(tail)):
                p=tail[j]
                if sigma*(p+1)**remaining<=2*n*p**remaining:
                    break
                yield from walk(n*p,sigma*(p+1),factors+(p,),j+1)
        yield from walk(c*q,S*(q+1),(q,),0)
