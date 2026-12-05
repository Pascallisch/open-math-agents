#!/usr/bin/env python3
from sympy import primerange, factorint, legendre_symbol
qs=[]
for q in primerange(43,103):
 if q%3==1 and legendre_symbol(q%13,13)==1:
  qs.append(q)
assert qs==[43,61,79]
assert legendre_symbol(105%11,11)==-1
assert legendre_symbol(105%31,31)==-1
assert (79+1)%5==0
assert 103**2+103-6==10706
for p in primerange(43,74):
 B=p*p;S=B+p+1; d=15*B-13*S;A=13*S-7
 assert 0<d<10706 and A%d
 print('H=',p,'Δ=',d,'singleton quotient/remainder=',divmod(A,d))
