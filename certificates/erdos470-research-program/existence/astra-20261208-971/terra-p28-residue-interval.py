#!/usr/bin/env python3
"""Exact least-residue versus both P28 ordering bounds, 33 pairs."""
from fractions import Fraction
from math import gcd,prod
f=((3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1))
x=88494327859513
V=prod(p**e for p,e in f); S=prod(sum(p**j for j in range(e+1)) for p,e in f)
def core(b):
 H=V*x**b; s=S*sum(x**j for j in range(b+1));return H,s,2*H-s
def T(b):
 H,s,d=core(b);return Fraction(2*H,d)
T1=T(1); D=2*V*(x-1)-S*x; Tinf=Fraction(2*V*(x-1),D)
L=1+Tinf.numerator//Tinf.denominator
U=1+max(int(t+t*t/(1+int(t)-t)) for t in (T1,Tinf))
assert L==100088415978312721 and U==23442785053952807949274232075347162
assert 2*L<U
assert V%9==0 and S%9==6 and x%3==1
pairs=set()
for b in range(1,14):
 if (b+1)%3==0 or (b+1)%4==0:continue
 for a in range(2,12):
  if any((b+1)*sum(pow(r,j,3) for j in range(a+1))%3==1 for r in (1,2)):
   pairs.add((b,a))
assert len(pairs)==33
full=[];only=[];neither=[]
for b in (1,4,6,9,10,12,13):
 H,s,d=core(b);c=gcd(2*H,s)
 assert c==6 and d>6
 modulus=s//c; residue=(6//c)*pow(2*H//c,-1,modulus)%modulus
 assert 0<residue<modulus and (2*H*residue-6)%s==0
 heights=(4,7,10) if b in (1,4,10,13) else (2,3,4,6,8,9,10)
 for a in heights:
  assert (b,a) in pairs
  p_small=residue>=(2*L)**a*U
  r_small=residue>=U**a*(2*L)
  assert not r_small or p_small
  (full if r_small else only if p_small else neither).append((b,a))
assert len(full)==10 and len(only)==9 and len(neither)==14
assert full==[(6,2),(6,3),(9,2),(9,3),(9,4),(10,4),(12,2),(12,3),(12,4),(13,4)]
assert [(b,a) for b,a in full if a==2]==[(6,2),(9,2),(12,2)]
print('L:',L,'U:',U)
print('fully excluded 10 pairs:',full)
print('p-small ordering excluded only, 9 pairs:',only)
print('neither ordering excluded, 14 pairs:',neither)
print('all three a=2 cases excluded without factoring')
