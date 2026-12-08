# Signed: Thing 2. Exact rank-three deficiency-six enumeration, no height cutoff.
from functools import lru_cache
from fractions import Fraction
from math import isqrt
from collections import Counter
C=Counter()
assert Fraction(1201,1200)**3 < Fraction(385,384)-Fraction(1,384*1201**3)
assert Fraction(389,388)*Fraction(100001,100000)**2 < Fraction(385,384)-Fraction(1,384*389*100001**2)
cap=100000
sieve=bytearray(b'\1')*(cap+1);sieve[0:2]=b'\0\0'
for i in range(2,isqrt(cap)+1):
    if sieve[i]:sieve[i*i::i]=b'\0'*len(sieve[i*i::i])
ps=[i for i in range(389,cap+1) if sieve[i]]
@lru_cache(maxsize=65536)
def geo(p,e):
    x=p**e
    return (p*x-1)//(p-1),x
def bnd(xs,es,mask):
    sol=den=u=v=1
    for i,(p,e) in enumerate(zip(xs,es)):
        a,b=geo(p,e);sol*=a;den*=b
        if mask>>i&1:u*=p;v*=p-1
        else:u*=a;v*=b
    return sol,den,u,v
@lru_cache(maxsize=65536)
def could_be_prime(n):
    if n<=cap:return bool(sieve[n])
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0:return n==p
    # A strong probable-prime filter. False positives may increase work but never prune a prime.
    k=n-1;j=0
    while k%2==0:k//=2;j+=1
    for a in (2,3,5,7,11,13):
        v=pow(a,k,n)
        if v in (1,n-1):continue
        for _ in range(j-1):
            v=v*v%n
            if v==n-1:break
        else:return False
    return True
def children(es,mask):
    i=min((i for i in range(len(es)) if mask>>i&1),key=lambda i:(es[i],-i))
    e=list(es);e[i]+=1
    return ((es,mask^(1<<i)),(tuple(e),mask))
hits=[]
def solve(xs,es,mask):
    q=[(es,mask)]
    while q:
        es,mask=q.pop()
        C['height nodes']+=1
        sol,den,u,v=bnd(xs,es,mask)
        if 384*sol>=385*den:continue
        if (385*v-384*u)*den>v:continue
        if not mask:
            C['exact leaves']+=1
            if 385*den-384*sol==1:hits.append((xs,es,den))
            continue
        q.extend(children(es,mask))
for i,p in enumerate(ps):
    if p>1200:break
    for q in ps[i+1:]:
        C['pairs checked']+=1
        if 384*(p+1)*(q+1)>=385*p*q:continue
        if 384*p*q*q*(p*q*q) <= (385*p*q*q-1)*(p-1)*(q-1)*(q-1):continue
        C['pairs retained']+=1
        pq=[((1,1),3)]
        while pq:
            es,mask=pq.pop(); C['pair boxes']+=1
            sol,den,u,v=bnd((p,q),es,mask)
            f=385*den-384*sol
            if f<=0:continue
            g=385*v-384*u
            if g<=0:pq.extend(children(es,mask));continue
            lo=max(q+1,384*sol//f+1)
            # For this height cell r < S/F + 1 + 1/F <= 384*u/g+2.
            hi=(384*u+2*g-1)//g
            lo|=1
            if hi<lo:continue
            if hi-lo>4:
                assert mask
                pq.extend(children(es,mask));continue
            C['enumerated pair boxes']+=1
            for r in range(lo,hi+1,2):
                C['last-base tests']+=1
                if not could_be_prime(r):continue
                solve((p,q,r),es+(1,),mask|4)
for xs,es,den in hits:
    assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in xs), (xs,es)
print(dict(C), 'hits',hits)
