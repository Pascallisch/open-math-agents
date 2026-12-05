#!/usr/bin/env python3
from fractions import Fraction
from math import gcd,isqrt
X=40005;S=79872
assert X==3**2*5*7*127
assert S==(1+3+9)*(1+5)*(1+7)*(1+127)
assert (2*X-S,gcd(2*X,S))==(138,6)
assert S==6*13312 and 2*X==6*13335
first_m=S//6+1
while first_m%2==0 or first_m%13==0:first_m+=1
first_e=6*first_m
prime=lambda n:n>=2 and all(n%d for d in range(2,isqrt(n)+1))
q=first_e+1
while not prime(q):q+=1
assert (first_m,first_e,q)==(13313,79878,79889)
upper=Fraction(S,X)
for i in range(138):
 r=q+2*i;upper*=Fraction(r,r-1)
assert upper<2
print('X,S,d,gcd',X,S,138,6)
print('first possible m,E,q',first_m,first_e,q)
print('138-base relaxed saturation <2:',upper<2)
