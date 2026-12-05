#!/usr/bin/env python3
"""Direct one/two adjustment pairs plus one derivative tuner; no BFS."""
from math import isqrt,prod,gcd
A,B=13335,13312
seed=((1974361,2),(1855171,4),(1847221,2))
U=prod(p**e for p,e in seed)
raw=B*prod(sum(p**i for i in range(e+1)) for p,e in seed)
assert raw%A==0
K=raw//A

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def search(l):
 # Each data entry is (z^22,P(z),d(z^22),P'(z)), all mod l.
 data={}
 for z in range(1,l):
  power=1; dpower=0; P=0; D=0
  for j in range(23):
   P=(P+power)%l;D=(D+dpower)%l
   dpower=(dpower*z+power)%l;power=power*z%l
  if P and not(l==23 and z==1):
   data[z]=(pow(z,22,l),P,22*pow(z,21,l)%l,D)
 zs=sorted(data,key=lambda z:(z!=l-1,z))
 for z in zs:
  z0,z1,zd0,zd1=data[z]
  # Search zero or one adjustment first.
  for x in [None]+zs:
   x0,x1=(1,1) if x is None else data[x][:2]
   if (K*x1*z1-U*x0*z0-23)%l==0 and (K*x1*zd1-U*x0*zd0)%l:
    return (() if x is None else (x,)),z
  # Search two independent adjustments, with the tuner held fixed.
  for x in zs:
   x0,x1=data[x][:2]
   for y in zs:
    y0,y1=data[y][:2]
    if (K*x1*y1*z1-U*x0*y0*z0-23)%l==0 and (K*x1*y1*zd1-U*x0*y0*zd0)%l:
     return (x,y),z
 raise AssertionError(l)

if __name__=='__main__':
 ps=[l for l in range(3,530,2) if prime(l)];assert len(ps)==98
 hist={};max_tries=0
 for l in ps:
  word,tuner=search(l)
  # Separate verification, using direct geometric powers and derivatives.
  def P(z):return sum(pow(z,i,l) for i in range(23))%l
  def D(z):return sum(i*pow(z,i-1,l) for i in range(1,23))%l
  assert all(z%l and P(z) for z in word+(tuner,))
  assert l!=23 or all(z not in (0,1) for z in word+(tuner,))
  x=prod(pow(z,22,l) for z in word)%l
  y=prod(P(z) for z in word)%l
  assert (K*y*P(tuner)-U*x*pow(tuner,22,l)-23)%l==0
  assert (K*y*D(tuner)-U*x*22*pow(tuner,21,l))%l!=0
  hist[len(word)+1]=hist.get(len(word)+1,0)+1
  if l in (3,5,7,11,13,23,127):print(l,'word',word,'tuner',tuner)
 print('verified',len(ps),'odd primes','block counts',hist)
