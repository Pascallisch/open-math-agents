"""Bound the rank of an odd, 3- and 5-free excess-six solution."""
from math import isqrt,prod
import json
limit=400000
composite=bytearray(limit+1)
for i in range(2,isqrt(limit)+1):
    if not composite[i]:
        composite[i*i::i]=bytes([1])*len(composite[i*i::i])
primes=[x for x in range(7,limit+1,2) if not composite[x]]
adj={}
for r in primes:
    if r>100000:break
    if r%3==1:
        for s in range(2*r-1,200001,6*r):
            if not composite[s]:
                adj.setdefault(s,[]).append(r)
used=set()
excluded=set()
for s in sorted(adj):
    if s in used:continue
    for r in adj[s]:
        if r not in used:
            used.update((r,s))
            excluded.add(s)
            break
regular=[p for p in primes if p%3==1 and p not in excluded]
exceptional=[p for p in primes if p%3==2 or p in excluded]
assert len(excluded)==1421
def threshold(t,numerator,denominator):
    choices=sorted(regular+exceptional[:t])
    lo=0
    hi=1
    def exceeds(k):
        xs=choices[:k]
        return denominator*prod(xs)>numerator*prod(p-1 for p in xs)
    while not exceeds(hi):
        lo,hi=hi,hi*2
        assert hi<=len(choices)
    while hi>lo+1:
        mid=(hi+lo)//2
        if exceeds(mid):hi=mid
        else:lo=mid
    return [t,hi,choices[hi-1]]
print(json.dumps(dict(matching=len(excluded),columns=['defect_allowance','min_distinct_exterior_primes','last_relaxed_prime'],tables={str(a)+'/'+str(b):[threshold(t,a,b) for t in range(11)] for a,b in [(2,1),(4,3),(3,2)]}),indent=2))
