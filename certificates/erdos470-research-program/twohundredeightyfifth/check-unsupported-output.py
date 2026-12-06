"""Exact tests of the rank-unrestricted output prime theorem."""
from math import gcd,prod
from random import Random
from functools import reduce
def val(n,p):
    v=0
    while n%p==0:n//=p;v+=1
    return v
def data(r,qs,bs,c=1):
    R=r*prod(q**b for q,b in zip(qs,bs))
    K=(r+1)*prod((q**(b+1)-1)//(q-1) for q,b in zip(qs,bs))
    if gcd(R,K)!=1:return
    t=(c*pow(R,-1,K))%K+K
    s=(t*R-c)//K
    assert t*R-s*K==c
    return R,K,t,s
primes=[p for p in range(3,200) if all(p%d for d in range(2,int(p**.5)+1))]
rng=Random(2856);checks=cases=0
for _ in range(13000):
    r,*qs=rng.sample(primes,rng.randrange(2,8))
    bs=[rng.choice((2,4,6,8,10,16,26)) for _ in qs]
    c=rng.choice((1,1,1,-3,15,23))
    d=data(r,qs,bs,c)
    if not d:continue
    R,K,t,s=d;G=reduce(gcd,bs)
    root=prod(q**(b//G) for q,b in zip(qs,bs))
    for p in [2,*primes]:
        if any(gcd(p-1,b+1)!=1 for b in bs) or K%p:continue
        V=sum(val(b+1,p) for b in bs);w=max(0,val(K,p)-V)
        if not w:continue
        modulus=p**w
        assert (r+1)%modulus==0
        assert (-t*pow(root,G,modulus)-c)%modulus==0
        if gcd(t*c,p)==1:
            assert pow(root,G,modulus)==(-c*pow(t,-1,modulus))%modulus
        checks+=1
    cases+=1
R,K,t,s=data(5,[11],[2])
assert K%19==0 and pow(-t,9,19)==18
R,K,t,s=data(31,[7],[2])
assert val(K,3)==1 and -t%3==2
assert checks>10000
print(f'{cases} exact residual equations, {checks} nontrivial local power/valuation checks; both caveats confirmed')
