"""Replay the completion using the excess equation solved directly for the larger prime."""
from math import gcd, isqrt
from sympy import divisor_sigma, isprime, primerange
y=3003**2
s=int(divisor_sigma(y))
g=2*y-s
found=[]
# P<Q entails (2y-s) P² - 2sP -s+2g < 0, since Q=(s(P+1)-2g)/(gP-s).
# The denominator gP-s must be positive since the numerator is positive.
upper=(s+isqrt(s*s+g*(s-2*g)))//g
for p in primerange(s//g+1,upper+1):
    q,rem=divmod(s*(p+1)-2*g,g*p-s)
    if not rem and q>p and isprime(q) and gcd(y,p*q)==1:
        n=y*p*q
        assert int(divisor_sigma(n))-2*n==1638
        assert n%637==n%1001==0 and 637+1001==1638
        found.append((int(p),q,n))
assert found==[(22051,16186903,3218864668078536477)]
print(found)
