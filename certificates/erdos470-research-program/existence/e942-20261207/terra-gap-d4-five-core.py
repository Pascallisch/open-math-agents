#!/usr/bin/env python3
from math import gcd,prod,isqrt
from fractions import Fraction
P6=prod((5,7,11,13,17,19))
assert P6==1616615
assert Fraction(2)-Fraction(4,35)-Fraction(17017,9216)==Fraction(12661,322560)>0
assert Fraction(2)-Fraction(4,P6)-Fraction(323323,165888)==Fraction(13664583043,268177029120)>0
for ps in ((5,7,13,17,41,43),(5,7,13,17,41,47)):
 assert all(all(p%i for i in range(2,isqrt(p)+1)) for p in ps)
 H=prod(p*p for p in ps);S=prod(p*p+p+1 for p in ps);D=2*H-S
 assert D>0 and gcd(H,S)==1 and 30*S<58*H-4
 print('bases, H, sigma(H), defect:',ps,H,S,D)
 print('Euler singleton quotient floor, remainder:',divmod(S+4,D))
print('exact support bounds pass')
