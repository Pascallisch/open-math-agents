#!/usr/bin/env python3
"""Independent exact character audit for the physical deficiency-six prefix."""
from math import gcd,isqrt,prod
blocks=((3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1))
x=88494327859513
V=prod(p**e for p,e in blocks)
S=prod(sum(p**i for i in range(e+1)) for p,e in blocks)
assert V==82976306365259554842894190549243502996050427505
assert S==165952612730517232736771811364921969129436479488
assert gcd(V,x)==1 and gcd(2*V,S)==6

for k,ells in ((2,(31,)),(3,(8539,)),(5,(2961121,)),(31,(311,2961121))):
 allowed=set(range(k))
 for ell in ells:
  assert ell>=2 and all(ell%d for d in range(2,isqrt(ell)+1))
  assert S%(6*ell)==0 and (ell-1)%k==0 and gcd(V//3,ell)==gcd(x,ell)==1
  C=pow(V//3,-1,ell)
  X=pow(x,(ell-1)//k,ell);Y=pow(C,(ell-1)//k,ell)
  current={b for b in range(k) if pow(X,b,ell)==Y}
  allowed &= current
  print('power, modulus, chi(x), chi(C), b classes:',k,ell,X,Y,sorted(current))
 assert not allowed
print('all four candidate power classes excluded for every integer b')
