"""Norm-five fixed Euler-base exclusion certificates, no p sweep."""
from math import isqrt
import json

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
cases=[(29,9801,910,[(11,1),(2251,209)]),
       (41,2049,160,[(13,1),(397,31)]),
       (101,201,10,[]),
       (269,13449,410,[])]
out=[]
for q,u,v,expected in cases:
 assert prime(q)
 D=4*q
 assert u*u-D*v*v==1
 zmax=isqrt(5*v*v)
 seeds=[]
 for z in range(1,zmax+1):
  x=isqrt(D*z*z+5)
  if x*x==D*z*z+5 and u*z-v*x<=0:seeds.append((x,z))
 assert seeds==expected
 if q==29:
  assert u%7==1 and D*v%7==0 and all(x%7==4 for x,z in seeds)
 if q==41:
  assert u%4==1 and D*v%4==0 and all(x%4==1 for x,z in seeds)
 out.append({'Euler_base':q,'unit':[u,v],'z_bound':zmax,'reduced_seeds':seeds})
print(json.dumps(out,indent=2))
