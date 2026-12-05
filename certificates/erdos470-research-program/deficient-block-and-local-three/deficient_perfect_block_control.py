#!/usr/bin/env python3
from math import isqrt,prod
F=((3,2),(7,2),(11,2),(13,2))
y=prod(p**e for p,e in F);sig=prod(sum(p**k for k in range(e+1)) for p,e in F);g=2*y-sig
assert y==3003**2 and sig==18035199 and g==819 and y%g==0
for q,b in F:
 A=y//q**b
 assert A==isqrt(A)**2 and A%2==1 and 2*A>=3*q+1
 print('q,b,A,parity margin:',q,b,A,2*A-3*q-1)
# Small q checks from the proof, not a search bound on the theorem.
for q in (5,7):
 assert not [A for A in range(1,(3*q+1)//2,2) if A>=q+4]
q=11
poss=[A for A in range(1,(3*q+1)//2,2) if A>=q+4 and (q-3)*A<q*q]
assert poss==[15] and all(isqrt(A)**2!=A for A in poss)
for b in range(2,22,2):
 G=(3**b+1)//2
 assert G>1 and G%3!=0
print('q=5,7 contradiction; q=11 only A=15, not square; q=3 controls passed')
