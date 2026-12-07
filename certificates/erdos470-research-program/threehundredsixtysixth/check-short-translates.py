"""Literal subset-sum controls for the R366 reserved-coin seed."""
from itertools import combinations
from math import gcd,isqrt

def prime(n):
    return n>1 and all(n%k for k in range(2,isqrt(n)+1))

def availability(a,p,q):
    d=[j for j in range(1,a+1) if a%j==0]
    assert sum(d)==2*a-6 and 3 in d
    full=1
    for coin in d: full|=full<<coin
    pro=1
    for coin in d[:-1]: pro|=pro<<coin
    T=a-6; M=2*a-6
    assert pro==((1<<(T+1))-1)^(1<<2)^(1<<(T-2))
    holes=[2,a-8,*range(a-5,a),a+2,M-2]
    assert full==((1<<(M+1))-1)^sum(1<<h for h in holes)
    coins=d+[p*j for j in d[:-1]]+[q,3*q]
    assert len(coins)==len(set(coins))
    bits=full
    for coin in coins[len(d):]:bits|=bits<<coin
    hi=(T-2)*p-1
    lo=7*p
    mask=(1<<(hi-lo+1))-1
    assert (bits>>lo)&mask==mask,(a,p,q,'ordinary')
    lo=4*p
    even=((1<<(2*((hi-lo)//2+1)))-1)//3
    assert (bits>>lo)&even==even,(a,p,q,'even')
    return hi-7*p+1,(hi-4*p)//2+1

def pairs(a):
    P=[p for p in range(a-2,2*a-10,2) if prime(p) and gcd(p,a)==1]
    for p,q in combinations(P,2):
        if q-p<=a-11:yield p,q

counts=[0,0,0]
gaps=set()
for a in (315,1155):
    cases=list(pairs(a))
    if a>315:
        cases=cases[::101]
        # Cover the small and large shift branches at this core too.
        cases+=[(p,q) for p,q in pairs(a) if p<4*a//3 and q-p in (2,4,6,8,10,12)][:12]
    for p,q in sorted(set(cases)):
        n,k=availability(a,p,q)
        counts[0]+=1
        counts[1]+=n
        counts[2]+=k
        gaps.add(q-p)
assert {2,4,6,8,10,12} <= gaps
print(*counts,'literal row pairs, ordinary targets and even targets, counting repeated target values across pairs')
