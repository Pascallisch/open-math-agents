#!/usr/bin/env python3
"""Independent inequality rectangles for an odd partner exponent >=3."""
from fractions import Fraction as F
from math import isqrt,prod

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def I(p,e):return F(p,p-1) if e is None else F(sum(p**j for j in range(e+1)),p**e)
P=(5,7,89,97);mn=(2,4,2,4);target=F(3,2)
def upper(r,q,b,c=None):return I(r,None)*I(5,b)*I(7,c)*I(89,None)*I(97,None)*I(q,None)
def residual(r,q,b,c=4):
 ps=(5,7,89,97,r,q);es=(b,c,2,4,3,3)
 H=prod(p**e for p,e in zip(ps,es))
 S=prod(sum(p**j for j in range(e+1)) for p,e in zip(ps,es))
 return 2*S-3*H
sat=prod(I(p,None) for p in P); x=2*sat*F(811,810)
assert F(3,3-x)==F(49268736,259195)<191
Smin=prod(I(p,e) for p,e in zip(P,mn))
rs=[r for r in range(17,191) if prime(r) and r not in P and r%3==1 and all((r+1)%p for p in P) and Smin*F(r+1,r)<target]
assert rs==[73,103,127,151,157,163]
for r in (73,103,127):assert Smin/I(5,2)*I(5,4)*F(r+1,r)>target
assert Smin/I(5,2)*I(5,6)*F(152,151)>target
bounds={}
for r in rs:
 b=2 if r in (73,103,127) else 4 if r==151 else None
 U=I(r,None)*I(5,b)*I(7,None)*I(89,None)*I(97,None)
 assert U<target
 bounds[r]=F(3,3-2*U)
assert all(bounds[r]<m for r,m in zip(rs,(1339,210,152,5435,8423,2821)))
pairs=[(r,q) for r in rs for q in range(811,8424,840) if q<bounds[r] and prime(q)]
assert pairs==[(73,811),(151,811),(151,3331),(151,5011),(157,811),(157,3331),(157,5011),(157,5851),(157,6691),(163,811)]
assert residual(73,811,2)>7
for r,q in ((151,811),(151,3331),(157,811),(163,811)):
 assert upper(r,q,2)<target and residual(r,q,4)>7
for q in (3331,5011):
 assert upper(157,q,4)<target and residual(157,q,6)>7
assert upper(151,5011,2)<target and upper(151,5011,4,4)<target
assert residual(151,5011,4,6)>7 and residual(151,5011,6,4)>7
for q in (5851,6691):
 assert upper(157,q,4)<target and upper(157,q,None,4)<target and residual(157,q,6,6)>7
print('r',rs,'q ceilings',[float(bounds[r]) for r in rs])
print('ten (r,q) pairs',pairs,'all excluded by exact inequality rectangles')
