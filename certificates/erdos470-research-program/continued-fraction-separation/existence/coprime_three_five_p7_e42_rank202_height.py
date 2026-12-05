"""Exact check of the rank-202 largest-prime lower bound, conditional on 147 compulsory bases."""
from sympy import primerange
from math import prod,gcd,isqrt
import json
P=[int(p) for p in primerange(7,10000) if p%3==2 and p not in (5,23,41)];f=lambda p:p*p+p+1
H0=prod(P[:147]);F=prod(f(p) for p in P[:147]);M=F//gcd(7,F);assert gcd(H0,M)==1
R=(-3*pow(H0*H0,-1,M))%M;root=isqrt(R-1)+1
U0=8*prod(f(p) for p in P[:200]);V0=14*prod(p*p for p in P[:200])
assert U0*f(9403)**2<=V0*9403**4
assert root>10**197*9402**54
Z=10**197;assert U0*f(4702)*f(Z)<=V0*4702**2*Z**2
bounds=[]
for j in range(148,202):
 U=8*prod(f(p) for p in P[:j-1]);V=14*prod(p*p for p in P[:j-1]);m=202-j
 def can(q):return U*f(q)**m*f(Z)>V*q**(2*m)*Z*Z
 lo,hi=2,4702
 while lo+1<hi:
  mid=(lo+hi)//2
  if can(mid):lo=mid
  else:hi=mid
 assert not can(hi)
 bounds.append({'index':j,'upper':lo})
D=prod(z['upper'] for z in bounds);assert root>10**227*D
print(json.dumps({'rank':202,'forced_prefix_count':147,'initial_second_largest_upper':9402,'initial_largest_strict_lower_power':197,'refined_second_largest_upper':4701,'refined_largest_strict_lower_power':227,'M_digits':len(str(M)),'R_digits':len(str(R)),'coordinate_bounds':bounds,'divisor_product_digits':len(str(D))},indent=2))
