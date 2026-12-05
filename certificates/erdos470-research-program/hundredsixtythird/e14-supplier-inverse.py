#!/usr/bin/env python3
from math import isqrt

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def sigma_prime(p,a):return sum(p**j for j in range(a+1))
def v7(n):
 k=0
 while n%7==0:k+=1;n//=7
 return k
for p,a in [(17,5),(23,2),(29,6),(41,1)]:
 assert prime(p) and v7(sigma_prime(p,a))==1
 print('supplier control p,a,p mod7,v7:',p,a,p%7,v7(sigma_prime(p,a)))
A=5**2*7**4*89**2*97**4
S=sigma_prime(5,2)*sigma_prime(7,4)*sigma_prime(89,2)*sigma_prime(97,4)
d=3*A-2*S
assert (A,S,d)==(42091957098930025,62222717238639001,1830436819512073)
assert d>0 and S>7 and (2*S)//d+1==68 and not prime(68)
assert divmod(2*S-7,d)==(67,1806167569969104)
# The bilinear residual identity, checked without assuming an equality.
p=17;a=5;J=3*A-d*p
F=2*S*sigma_prime(p,a)-3*A*p**a
assert J*sigma_prime(p,a-1)==d+F
print('prefix A,S,d:',A,S,d,'repeated base:',(2*S)//d+1,'singleton quotient/remainder:',divmod(2*S-7,d))
