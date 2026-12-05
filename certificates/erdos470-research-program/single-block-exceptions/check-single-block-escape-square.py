#!/usr/bin/env python3
from fractions import Fraction
from math import isqrt,gcd

def prime(n):return n>1 and all(n%i for i in range(2,isqrt(n)+1))
count=0;prime_pairs=[]
for p in range(7,2000,4): # p=3 mod4
 if not prime(p):continue
 for a in range(2,10):
  L=Fraction((p-1)**3*p**a,p**(a+1)-1)
  U=Fraction((p-1)**2*p**a,p**a+p-2)
  assert L>p*p-3*p+2 and U<(p-1)**2
  if a==2:
   low=p*p-3*p+3
   assert L==low-Fraction(3,p*p+p+1)
   assert U==p*p-3*p+6-Fraction(12,p+2)
   candidates=[q for q in range(low,p*p-3*p+6) if L<=q<U and prime(q)]
   q=low
   assert candidates==([q] if prime(q) else [])
   if prime(q):prime_pairs.append((p,q))
   for g in (1,3,5):
    # Formal y and formal sigma(y) satisfy the escape identity; no actual y is asserted.
    y=g*(p-1)//2; SY=g*(p-2);H=y*p*p;SH=SY*(p*p+p+1);d=2*H-SH
    assert d==g*(p+2)
    assert SH*(q+1)-2*H*q==2*g*(p-4)
  count+=1
print('prime/exponent rational-window checks:',count,'a=2 prime pairs found:',len(prime_pairs),'first:',prime_pairs[:8])
# With E=6, g|E odd gives only g=1,3: neither yields an admissible escape.
for g in (1,3):
 p=4+6//(2*g)
 assert g*(p-4)==3
 assert (p%4!=3) or (isqrt(g*(p-1)//2)**2!=g*(p-1)//2)
print('E=6 a=2 candidates eliminated: (g,p,y)=(1,7,3),(3,5,6)')
# Odd square coprime to 3 makes 2y+1 composite unless y=1.
for t in range(3,501,2):
 y=t*t;p=2*y+1
 if t%3: assert p%3==0 and p>3
print('square/3 compatibility verified on sample roots')
print('All finite algebra checks passed; no actual almost-perfect input asserted.')
