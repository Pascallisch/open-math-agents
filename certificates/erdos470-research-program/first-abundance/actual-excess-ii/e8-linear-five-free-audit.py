#!/usr/bin/env python3
from fractions import Fraction
from math import isqrt

def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
ps=[p for p in range(11,114) if prime(p)]
assert len(ps)==26 and ps[-1]==113
U=Fraction(1); z=1
for k,p in enumerate(ps,1):
 z*=p; U*=Fraction(p,p-1)
 floor=2-Fraction(1,z)-Fraction(2,z*z)
 assert U<floor,(k,p)
print('PASS: all ranks 1 through 26, 3/5/7-free support; final prime',ps[-1])
from math import gcd,prod
p27=ps+[127]
U27=prod((Fraction(p,p-1) for p in p27),start=Fraction(1))
assert U27>2
control=ps+[193]
z=11*prod(control); t=2*z-5
I=prod((sum((Fraction(1,p**j) for j in range(5 if p==11 else 3)),start=Fraction(0)) for p in control),start=Fraction(1))
U=prod((Fraction(p,p-1) for p in control),start=Fraction(1))
assert I<2<U and gcd(z,t)==gcd(21,z*t)==1
print('PASS: 27-base saturation upper exceeds 2; 193 replacement straddles 2 with local coprimality (t primality not claimed)')
