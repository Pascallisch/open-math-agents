#!/usr/bin/env python3
"""Independent modular-root replay; SymPy; no factorization of cofactors."""
from math import gcd,isqrt
from sympy import primerange,sqrt_mod
limit=10_000_000
pairs=tuples=eligible=roots=hits=0
for q in primerange(103,isqrt(limit+7)+1):
 a=3
 while True:
  L=sum(q**j for j in range(a))
  if L>limit+7:break
  pairs+=1
  kmax=(limit+7)//L; tuples+=kmax
  J=q*L+1
  if gcd(15,J)==1:
   eligible+=1
   hmax=isqrt((kmax*J-7*q)//15)
   for r in sqrt_mod((-7*q*pow(15,-1,J))%J,J,all_roots=True):
    roots+=1
    for h in range(r if r else J,hmax+1,J):
     n=15*h*h+7*q
     assert n%J==0
     k=n//J
     if 1<=k<=kmax:
      hits+=1; print('arithmetic square',q,a,k,h)
  a+=2
print('pairs',pairs,'tuples',tuples,'coprime-J',eligible,'residue-roots',roots,'arithmetic-squares',hits)
