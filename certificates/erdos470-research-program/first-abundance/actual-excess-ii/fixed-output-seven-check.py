#!/usr/bin/env python3
"""Check the six bounded discriminants; the infinite tail is analytic."""
from math import isqrt
roots=[]
for b in range(1,4):
 for e in (0,1):
  A=3**e*7**b
  disc=4*A-3
  q=isqrt(disc)
  if q*q==disc and q%2:
   p=(q-1)//2
   assert p*p+p+1==A
   roots.append((b,e,p))
assert roots==[(1,0,2),(1,1,4),(3,0,18)]
assert all(p%2==0 for b,e,p in roots)
print('b,epsilon,p integer roots:',roots)
print('all are even; no odd repeated-base primes for b<=3')
