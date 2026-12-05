#!/usr/bin/env python3
"""Exact finite checks for k=14632 and Fermat-output suppliers."""
from math import isqrt
A=8633;B=8064;k=14632
def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
for l in (5,17,257,65537):
 assert prime(l) and B%l
 roots=[x for x in range(l) if (x-1+k*pow(x,5,l))%l==0]
 signs=[(x,pow((A*x)%l,(l-1)//2,l)) for x in roots]
 print('modulus',l,'roots',roots,'Euler characters',signs)
 if l==5:assert roots==[2] and signs==[(2,1)]
 if l==17:assert roots==[4] and signs==[(4,16)]
 if l==257:assert roots==[16,48] and signs==[(16,256),(48,1)]
 if l==65537:assert not roots
assert all(not prime(257*j+1) for j in (2,4))
assert prime(1543) and 1543==257*6+1
assert A*1543**256>(2*k+1)*10**815
print('first odd prime supplier at 257:',1543,'certified bound r > 10^163')
