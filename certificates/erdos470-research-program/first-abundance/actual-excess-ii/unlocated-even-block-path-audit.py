#!/usr/bin/env python3
"""Four planted paths; not a census or full inversion implementation."""
from fractions import Fraction
from math import prod
from sympy import factorint

def sigma(p,a):return sum(p**i for i in range(a+1))
def v3(x):
 n=0
 while x%3==0:x//=3;n+=1
 return n

def planted(blocks,exceptions,H3,expected):
 m=prod(p**a for p,a in blocks.items());sig=prod(sigma(p,a) for p,a in blocks.items());ratio=Fraction(sig,m)
 assert Fraction(1)<ratio<Fraction(3)
 A,h=ratio.numerator,ratio.denominator
 assert A%2 and h%2
 W=1;SW=1;remaining=dict(blocks);r=ratio;path=[];segment=[];budgets=[]
 while r!=1:
  assert 1<r<3 and r.denominator>1
  p=min(factorint(r.denominator));assert p in remaining
  a=remaining.pop(p);path.append(p)
  if p in exceptions:
   budget=sum(1 for z in factorint(h*SW) if z%3==2)+1+v3(A)+H3
   assert len(segment)<=budget
   budgets.append((len(segment),budget));segment=[]
   assert a==exceptions[p] and a>2 and a%2==0
   W*=p**a;SW*=sigma(p,a)
  else:
   assert a==2;segment.append(p)
  r/=Fraction(sigma(p,a),p**a)
 budget=sum(1 for z in factorint(h*SW) if z%3==2)+1+v3(A)+H3
 assert len(segment)<=budget and not remaining
 assert path==expected
 print('I=',ratio,'path',path,'pre-exception budgets',budgets,'final segment',len(segment),'/',budget)
 return ratio
# Sharp ω₂(h)+4 example in the actual (1,2), 3∤A scope.
r=planted({3:2,5:2,31:2,37:2,43:4},{43:4},2,[5,31,3,37,43])
assert r<2 and r.numerator%3 and sum(p%3==2 for p in factorint(r.denominator))==1
# Exceptional 3 appears directly after the first 1-mod-3 square.
planted({3:4,13:2,19:2,31:2,37:2},{3:4},4,[13,3,19,31,37])
# Beyond the old (1,2) range.
r=planted({3:2,5:2,7:2,13:2,43:4},{43:4},2,[5,7,3,13,43])
assert 2<r<3
# Two unlocated exceptional blocks with the same finite menu.
planted({3:2,5:4,7:4},{5:4,7:4},2,[3,5,7])
