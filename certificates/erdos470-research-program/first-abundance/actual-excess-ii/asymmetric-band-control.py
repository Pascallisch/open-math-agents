#!/usr/bin/env python3
"""Check one actual-E witness and a nearby normalized-row gap."""
from itertools import product
from math import gcd,isqrt,prod
x,y=44029,44041
assert all(n>=2 and all(n%d for d in range(2,isqrt(n)+1)) for n in (x,y))
ds=sorted(prod(p**a for p,a in zip((3,7,11,13),v)) for v in product(range(3),repeat=4))
K=3003**2; D=819; S=22021; N=K*x*y
assert len(ds)==len(set(ds))==81 and sum(ds)==D*S and 2*K-sum(ds)==D
sigN=sum(ds)*(x+1)*(y+1); E=sigN-2*N
assert E==270517338==D*330302
assert gcd(D,x+y)==1 and (x+y)//gcd(D,x+y)>S+1
assert 5733==7*D and 3003+1911==6*D
witness=[y*5733]+[d for d in ds if d not in (3003,1911)]
assert sum(witness)==E and len(witness)==len(set(witness))
assert all(d<N and N%d==0 for d in witness)
for p in (3,7,11,13,x,y):
  a=0; u=N
  while u%p==0:a+=1;u//=p
  sigma_block=sum(p**j for j in range(a+1))
  assert sigN//sigma_block*sum(p**j for j in range(a)) < 2*(N//p)
assert (7*x,7*y+S)==(308203,330308)
formal=330309
assert 6*y+S<formal<8*x and formal>7*y+S and gcd(x*y,formal)==1
assert 330302==7*y+S-6
print('actual N',N,'E',E,'normalized e',E//D,'literal proper-divisor witness',len(witness))
print('paired gcd',gcd(D,x+y),'band n=7',7*x,7*y+S,'actual target',E//D)
print('formal normalized-row gap target',formal,'gcd(T,target)',gcd(x*y,formal))
