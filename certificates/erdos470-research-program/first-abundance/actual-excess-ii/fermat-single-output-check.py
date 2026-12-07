#!/usr/bin/env python3
"""Exact bounded roots for the four small 2,3-order outputs and 31,43."""
from math import isqrt

def F(p,d): return sum(p**j for j in range(d))
def roots(L,d,B):
 out=[]
 for b in range(1,B+1):
  for c in ((1,d) if d in (3,5) else (1,)):
   target=c*L**b
   if d==3:
    D=4*target-3;t=isqrt(D)
    if t*t!=D or t%2==0:continue
    p=(t-1)//2
   else:
    lo,hi=1,2
    while F(hi,d)<target:hi*=2
    while lo+1<hi:
     m=(lo+hi)//2
     if F(m,d)<target:lo=m
     else:hi=m
    if F(hi,d)!=target:continue
    p=hi
   assert F(p,d)==target
   oddprime=p%2==1 and p>=3 and all(p%q for q in range(2,isqrt(p)+1))
   out.append((b,c,p,oddprime))
 return out
expect={7:[(1,1,2,False),(1,3,4,False),(3,1,18,False)],13:[(1,1,3,True),(2,3,22,False)],19:[(1,3,7,True)],31:[(1,1,5,True)],37:[(1,3,10,False)],43:[(1,1,6,False)]}
for L in (7,13,19,31,37,43):
 got=roots(L,3,3);assert got==expect[L];print('square',L,got)
assert roots(31,3,10)==[(1,1,5,True)]
assert roots(31,5,10)==[(1,1,2,False)]
assert roots(43,3,10)==[(1,1,6,False)]
assert roots(43,7,10)==[]
print('L=31 d=3,5 and L=43 d=3,7: exact roots through b=10 checked')
