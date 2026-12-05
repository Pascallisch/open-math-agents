#!/usr/bin/env python3
from math import gcd,isqrt
M,B,g=315,127,3
sigma=lambda n:sum(d+(n//d if d*d!=n else 0) for d in range(1,isqrt(n)+1) if n%d==0)
D=[d for d in range(1,M) if M%d==0]
C=[d*a for d in D for a in (1,B)]
W=sum(C);bits=1
for c in C:bits|=bits<<c
mask=((1<<(W-g+1))-1)^((1<<g)-1)
assert bits&mask==mask
X=M*B;W1=W+M;boost=bits|(bits<<M)
mask1=((1<<(W1-g+1))-1)^((1<<g)-1)
assert boost&mask1==mask1
q=39551
assert all(q%d for d in range(2,isqrt(q)+1))
assert sigma(X)<2*X and sigma(X)-X==W1
assert W-2*g+1<q<=W1-2*g+1
assert gcd(2*X,sigma(X))==6>=g
print('M,B,X',M,B,X,'deficiency',2*X-sigma(X),'gcd',gcd(2*X,sigma(X)))
print('old and boosted sums',W,W1,'fresh prime',q,'cutoffs',W-2*g+1,W1-2*g+1)
