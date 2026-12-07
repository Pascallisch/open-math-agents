#!/usr/bin/env python3
from fractions import Fraction
from math import gcd,isqrt,prod
ps=(5,11,17,19,23,29,31,37,41)
def prime(n):return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def sigma(n):return sum(d+(n//d if d*d<n else 0) for d in range(1,isqrt(n)+1) if n%d==0)
assert all(prime(p) for p in ps)
u=prod((Fraction(p,p-1) for p in ps),start=Fraction(1))
assert u==Fraction(10131543907,5573836800) and Fraction(13,7)-u==Fraction(219867293,5573836800)>0
print('nine-base saturation:',u,'gap to 13/7:',Fraction(13,7)-u)
for z in (5,187):
 H=z*z;S=sigma(H);E=14*S-26*H; residual=7*S-13*H-4
 assert gcd(z,273)==1 and z%7 in (2,5)
 assert E==2*residual+8 and E<0
 print('z, sigma(z²), target residual, true E:',z,S,residual,E)
