"""Exhaust small positive controls and illustrate the exact role of primality."""
from math import gcd, isqrt
from fractions import Fraction
def prime(s):
    return s>=2 and all(s%p for p in range(2,isqrt(s)+1))
primes=[s for s in range(2,90) if prime(s)]
seen=[0,0,0]
exact=0
for C in range(2,15):
    for D in range(C+1,3*C+1):
        B=int(Fraction(2*C,D-C)+Fraction(1,2))
        for r in range(2,2*C+3):
            h=D*r-C*(r+1)
            for s in primes:
                if s<r: continue
                residual=C*(r+1)-h*s
                if residual<=0: continue
                assert r<=B
                for k in range(1,C):
                    S=C*(r+1)-k
                    seen[(h>0)-(h<0)+1]+=1
                    if (residual-k)%(S*(S+1))==0:
                        assert residual==k
                        exact+=1
assert all(seen) and exact>0
# If the larger terminal can be composite, the formal root -15 of the
# fixed-r equation yields odd composite controls in its class for every m.
C,D,k,r,neg=4,5,1,3,-15
assert C*(r+1)*(neg+1)-D*r*neg==k
for m in range(1,101):
    s=neg+2*abs(neg)*m
    assert s>r and s%2 and not prime(s)
    actual=C*(r+1)*(s+1)-D*r*s
    assert actual>k and (actual-k)%m==0
print('Positive controls by sign of h:',seen,'exact solutions:',exact)
print('Odd composite-terminal controls checked at moduli 1 through 100.')
