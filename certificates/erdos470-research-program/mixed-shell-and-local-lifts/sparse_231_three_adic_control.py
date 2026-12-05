#!/usr/bin/env python3
from math import gcd,isqrt

def prime(n):
 if n<2:return False
 if n%2==0:return n==2
 return all(n%d for d in range(3,isqrt(n)+1,2))
def val(n,p):
 v=0
 while n%p==0:n//=p;v+=1
 return v
# Exact order certificate used in the optional 29 block.
assert pow(43,28,29)==1
assert all(pow(43,28//ell,29)!=1 for ell in (2,7))
# j=1, n=4 local control.
r=3778047258451;x=43;S=1+43+43**2
assert all(prime(p) for p in (r,43,631,467,2022509239))
assert S==3*631 and r+1==4*467*2022509239
assert r%43==1 and gcd(r*x,1155)==1
T=r*x*x; ST=(r+1)*S;res=64*ST-77*T-1
assert gcd(T,ST)==1 and T%512==123
assert val(ST,3)==val(77*T+1,3)==1
M=512*81*5*7*11*631
assert res%M==0 and pow((-77*r)%631,315,631)==1
assert pow(77,233,467)==466
N=231*T;E=6*(64*ST-77*T)
assert N==1613675766982332669 and E==-481043645228805114
print('r,x,t,sigma(t)',r,x,T,ST)
print('residual',res,'modulus',M,'v3 pair',val(ST,3),val(77*T+1,3))
print('631 splits, 467 inert; N',N,'actual excess',E)
