"""Verify the complementary proper-divisor targets, traversing the second factor first."""

from hashlib import sha256
from math import gcd, isqrt, prod


h = 3*5*7*11
ds = [1]
for p in (3,5,7,11):
    ds += [p*d for d in ds]
s = sum(ds)
deficiency = 2*h-s
reach = 1
for d in ds:
    reach |= reach << d


def attainable(x):
    return 0 <= x <= s and (reach >> x) & 1


assert {x for x in range(s+1) if not attainable(x)} == {2,1147,1150,1151,1152,1153,1154,1157,2302}
for p in range(3,385,2):
    assert attainable(deficiency*p)
least = next(i for i in range(385,1000,2) if gcd(i,h) == 1)
max_v = s*(least+1)//(deficiency*least-s)
pairs = []
overlap = 0
for v in range(least+2,max_v+1,2):
    if gcd(v,h) != 1:
        continue
    max_u = min(v-1,s*(v+1)//(deficiency*v-s))
    for u in range(least,max_u+1,2):
        if gcd(u,h) != 1:
            continue
        # The excess of the four layers is the amount to omit from their proper divisors.
        excess = s*(u+1)*(v+1) - 2*h*u*v
        assert excess >= 0
        found = False
        for omit_v in range(min(s,excess//v)+1):
            if not attainable(omit_v):
                continue
            left = excess-omit_v*v
            lo,hi = max(0,(left-s+u-1)//u),min(s,left//u)
            if any(attainable(b) and attainable(left-b*u) for b in range(lo,hi+1)):
                found = True
                break
        assert found, (u,v)
        pairs.append((u,v))
        overlap += gcd(u,v) != 1
assert (least,max_v,len(pairs),overlap) == (389,29952,30299,855)
digest = sha256("".join(f"{u} {v}\n" for u,v in sorted(pairs)).encode()).hexdigest()
print("All",len(pairs),"four-layer excesses were recovered by omission; shared-factor pairs:",overlap)
print("Sorted pair digest:",digest)

# Build numerical representations in the proof team's four examples by a second
# reconstruction of the core subset sums and a direct sum of properly scaled divisors.
paths = {0: ()}
for d in reversed(ds):
    new = {v+d: subset+(d,) for v,subset in paths.items()}
    paths.update(new)


def numerical_control(bs, weights):
    q = prod(bs)
    n = h*q
    assert sum(q//label * value for label,value in weights.items()) == q
    chosen = {d*q for d in ds if d != h}
    for label,value in weights.items():
        assert q % label == 0
        new = {d*(q//label) for d in paths[6*value]}
        assert not (chosen & new)
        chosen.update(new)
    assert sum(chosen) == n and all(0 < d < n and n%d == 0 for d in chosen)
    inputs = (3,5,7,11)+bs
    assert len(set(inputs)) == len(inputs)
    assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in inputs)
    sigma = prod(p+1 for p in inputs)
    assert sigma > 2*n and all(sigma//(p+1) < 2*(n//p) for p in inputs)
    print("Recovered primitive abundant control",n,"excess",sigma-2*n)


for bs in ((757,761),(1117,1123,1129),(1109,1117,1123)):
    k = len(bs)
    weights = {p:p//k for p in bs}
    if len({p%k for p in bs}) == 1:
        r = bs[0]%k
        for q in bs[k-r:]:
            weights[q] += 1
            for p in bs[:k-r]:
                weights[p*q] = (q-p)//k
    else:
        p = next(x for x in bs if all((x%k)*y <= (y%k)*x for y in bs))
        weights[p] += p%k
        for q in bs:
            if q!=p:
                weights[p*q] = ((q%k)*p-(p%k)*q)//k
    numerical_control(bs,weights)
bs = (1423,1427,1429,1439)
weights = dict(zip(bs,(384,384,301,360)))
weights.update({bs[0]*q:y for q,y in zip(bs[1:],(109,377,4))})
numerical_control(bs,weights)
