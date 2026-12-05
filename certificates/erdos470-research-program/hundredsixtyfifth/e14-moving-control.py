"""Exact factor-level checks, not searches for abundancy."""
from fractions import Fraction
from math import isqrt,prod
def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))
q=211;t=3889
rows=[((q+1)//4,(53,)),((q*q+1)//2,(113,197)),((q**7-1)//(q-1)//7,(307189,41233879))]
assert all(prime(p) for p in (q,t))
for m,fs in rows:
    assert prod(fs)==m and all(prime(p) for p in fs)
    for p in fs:
        assert pow((-21*q*t)%p,(p-1)//2,p)==1
    for v in (-21*q,t):
        assert prod(1 if pow(v%p,(p-1)//2,p)==1 else -1 for p in fs)==-1
cap=prod(Fraction(p,p-1) for p in (5,7,89,97,181))
assert cap==Fraction(10938011,7299072)<Fraction(3,2)
print('Same partner passes Phi2, Phi4, Phi7 checks at every output:',q,t,rows)
print('K=7q single-exterior saturation bound:',cap)
