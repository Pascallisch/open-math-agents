#!/usr/bin/env python3
"""Exact local prime-square inversion over one fixed square core."""
from math import prod
from sympy import factorint,isprime,legendre_symbol
A=5**2*7**4*89**2*97**4
S=sum(5**j for j in range(3))*sum(7**j for j in range(5))*sum(89**j for j in range(3))*sum(97**j for j in range(5))
assert (A,S)==(42091957098930025,62222717238639001)
N=2*S+1;fac=factorint(N)
assert fac=={3:1,223:1,186017091894287:1}
assert all(isprime(p) for p in fac) and prod(p**e for p,e in fac.items())==N
assert (N//223)%223==212 and (N//186017091894287)%186017091894287==669
stats={1:[0,0],7:[0,0]};survivors=[]
for d in range(1,1001,12):
 df=factorint(d)
 for w in (1,7):
  if any(l not in (2,3,w) and legendre_symbol((3*w)%l,l)!=1 for l in df):continue
  stats[w][0]+=1
  n=2*S+d; fs=factorint(n)
  # All these numbers are <2^64; SymPy's isprime uses deterministic 64-bit bases.
  assert n<2**64 and all(isprime(p) for p in fs) and prod(p**e for p,e in fs.items())==n
  for p in fs:
   if p in (3,5,7,89,97):continue
   if (n//p-d)%p:continue
   stats[w][1]+=1;survivors.append((w,d,p))
assert stats=={1:[48,0],7:[30,2]}
assert survivors==[(7,49,17),(7,445,13)]
# p=13 is forbidden for an E14 weird witness; p=17 overshoots 3/2.
D17=3*A*17**2-2*S*(1+17+17**2)
assert D17==-1711021579752014939<0
print('2*sigma(A)+1 factorization:',fac,'D=1 leaves no allowed prime')
print('split-D counts and p² survivors:',stats,survivors)
print('p=17 minimum normalized deficit:',D17,'p=13 excluded for E14 weirdness')
