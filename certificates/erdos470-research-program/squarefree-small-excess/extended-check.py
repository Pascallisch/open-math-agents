"""Independent construction of the scout's disjoint-pair certificate."""
from math import isqrt,prod
limit=400000
composite=bytearray(limit+1)
for a in range(2,isqrt(limit)+1):
    if not composite[a]:
        for multiple in range(a*a,limit+1,a):composite[multiple]=1
primes=[v for v in range(7,limit+1,6) if not composite[v]]
adj={}
for a in primes:
    if a>100000:break
    for b in range(2*a-1,200001,6*a):
        if not composite[b]:
            adj.setdefault(b,[]).append(a)
occupied=set()
omit=set()
for b in sorted(adj):
    if b in occupied:continue
    for a in adj[b]:
        if a not in occupied:
            occupied.update((a,b))
            omit.add(b)
            break
P=[p for p in primes if p not in omit]
print('disjoint pairs',len(omit))
for count,x,y in [(17,17,12),(12281,2,1)]:
    C=P[:count-1]
    lhs=y*prod(p+1 for p in C)
    rhs=x*prod(C)
    assert lhs<=rhs and lhs*(P[count-1]+1)>rhs*P[count-1]
    print('threshold',x,y,count,P[count-1])
