"""Tests in the two quadratic fields of discriminants -56 and -88."""
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, prod
from sympy import factorint, kronecker_symbol, primerange, sqrt_mod

@lru_cache(maxsize=None)
def form_type(t, p):
    disc=-8*t
    if kronecker_symbol(disc, p)!=1:
        return -1
    # A split odd prime p gives (p, 2b, c) with b² = −2t mod p.
    b=2*int(sqrt_mod(-2*t,p)); a=p; c=(b*b-disc)//(4*p)
    while True:
        k=(a-b)//(2*a)
        c,b=a*k*k+b*k+c,b+2*a*k
        if a<=c:break
        a,b,c=c,-b,a
    assert abs(b)<=a<=c and b*b-4*a*c==disc
    if t==7:return {1:0,2:2,3:1}[a]
    if t==11:return {1:0,2:1}[a]
    raise ValueError(t)

def classes(t,factors):
    h=4 if t==7 else 2
    reach={0}
    for p,e in factors.items():
        j=form_type(t,int(p))
        if j<0:return set()
        reach={(v+sgn*j*e)%h for v in reach for sgn in (-1,1)}
    return reach

def direct_form(t,n):
    for y in range(isqrt(n//t)+1):
        a=n-t*y*y
        x=isqrt(a//2)
        if 2*x*x==a and gcd(x,y)==1:return (x,y)
    return None
