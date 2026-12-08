# Signed: Thing 2. Exact squarefree rank-three deficiency-six search, stdlib only.
from fractions import Fraction as F
from math import isqrt
from collections import Counter
C=Counter()
assert F(1201,1200)**3 < F(385,384)-F(1,384*1201**3)
assert F(389,388)*F(100001,100000)**2 < F(385,384)-F(1,384*389*100001**2)
cap=100000
sieve=bytearray(b'\1')*(cap+1)
sieve[0:2]=b'\0\0'
for i in range(2,isqrt(cap)+1):
    if sieve[i]:sieve[i*i::i]=b'\0'*len(sieve[i*i::i])
ps=[i for i in range(389,cap+1) if sieve[i]]
hits=[]
for i,p in enumerate(ps):
    if p>1200:break
    for q in ps[i+1:]:
        X=p*q; S=384*(p+1)*(q+1); F0=385*X-S
        C['pairs checked']+=1
        if F0<=0:continue
        r,rem=divmod(S+1,F0)
        if rem or r<=q or not r%2:continue
        C['integer odd last-base candidates']+=1
        print('integer candidate',p,q,r)
        if r<=cap:
            prime=bool(sieve[r])
        else:
            prime=all(r%d for d in range(3,isqrt(r)+1,2))
        if prime:
            assert 385*p*q*r-384*(p+1)*(q+1)*(r+1)==1
            hits.append((p,q,r,p*q*r))
print(dict(C),'hits',hits)
