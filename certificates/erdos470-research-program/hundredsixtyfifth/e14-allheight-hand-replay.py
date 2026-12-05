#!/usr/bin/env python3
"""Independent short inequality-table replay of sole-q/singleton-r branch."""
from fractions import Fraction as F
from math import isqrt,prod

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def idx(p,e):return F(p,p-1) if e is None else F(sum(p**j for j in range(e+1)),p**e)
P=(5,7,89,97);mn=(2,4,2,4);target=F(3,2)
def core_idx(r,es):return F(r+1,r)*prod(idx(p,e) for p,e in zip(P,es))
def min_residual(r,q,b,c=4):
 es=(b,c,2,4,3);ps=(5,7,89,97,q)
 H=r*prod(p**e for p,e in zip(ps,es))
 S=(r+1)*prod(sum(p**j for j in range(e+1)) for p,e in zip(ps,es))
 return 2*S-3*H
def upper(r,q,b,c=None):
 return F(r+1,r)*idx(5,b)*idx(7,c)*idx(89,None)*idx(97,None)*idx(q,None)
assert [x for x in range(840) if x%24==19 and x%7==6 and x%5==1]==[811]
sat=prod(idx(p,None) for p in P)
assert sat==F(302155,202752)
assert (2*sat*F(811,810))/(3-2*sat*F(811,810))==F(49009541,259195)<190
Smin=core_idx(1,mn)/2 # removes the artificial singleton factor 2
rs=[]
for r in range(17,190):
 if r in P or r%3!=1 or not prime(r) or any((r+1)%p==0 for p in P):continue
 if Smin*F(r+1,r)<target:rs.append(r)
assert rs==[73,103,127,151,157,163]
# Prefix exponent restrictions, verified independently with fixed minima.
for r in (73,103,127):assert core_idx(r,(4,4,2,4))>target
assert core_idx(151,(6,4,2,4))>target
# Uniform below-target upper bound on I(Ar), avoiding singular limits.
bounds={}
for r in rs:
 b=2 if r in (73,103,127) else 4 if r==151 else None
 U=F(r+1,r)*idx(5,b)*idx(7,None)*idx(89,None)*idx(97,None)
 assert U<target
 bounds[r]=F(3,3-2*U)
assert all(bounds[r]<limit for r,limit in zip(rs,(1070,206,150,4389,6278,2550)))
pairs=[]
for r in rs:
 for q in range(811,6279,840):
  if q<bounds[r] and prime(q):pairs.append((r,q))
assert pairs==[(73,811),(151,811),(151,3331),(157,811),(157,3331),(157,5011),(157,5851),(163,811)]
# Direct case table: each lower-overshoot covers all larger exponents;
# each upper-deficiency covers all larger values of the saturated axes.
assert min_residual(73,811,2)>7
for r,q in ((151,811),(151,3331),(157,811),(163,811)):
 assert upper(r,q,2)<target and min_residual(r,q,4)>7
assert upper(157,3331,4)<target and min_residual(157,3331,6)>7
assert upper(157,5011,4)<target
assert upper(157,5011,None,4)<target and min_residual(157,5011,6,6)>7
assert upper(157,5851,6)<target
assert upper(157,5851,None,4)<target and min_residual(157,5851,8,6)>7
print('r:',rs,'q ceilings:',[float(bounds[r]) for r in rs])
print('prime pairs:',pairs,'all eight excluded by direct lower/upper inequality table')
