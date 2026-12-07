"""Exact checks at X=4 with an arbitrary orientation of the middle prime."""
from math import gcd, isqrt, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def actual(s, primes):
    return s * prod(q + 1 for q in primes) - (s + 1) * prod(primes)


def ceiling(n, d):
    return -(-n // d)


def f(s, p, z):
    return p * ceiling(p - s - 1, z - p)


for v in range(-30, 31):
    for a in range(2, 101, 2):
        s, b = 1049, 4 - 6 * v
        u = 3 * s + 2 * v
        primes = (u-a, u, u+a+b)
        j = 2*a*(a+b) + 24*v*v - 29*v + 5 - 3*s
        assert actual(s, primes) == j*(s+v) + v*(v-1)*(5-8*v)

for a in [42, 482, 572, 662]:
    s, rem = divmod(2*a*(a+46) + 1383, 3)
    assert rem == 0 and s % 4 == 1
    u = 3*s-14
    primes = (u-a, u, u+a+46)
    assert all(prime(q) for q in primes)
    assert sum(q % 3 == 2 for q in primes) == 1 and sum(primes) == 9*s+4
    e = actual(s, primes)
    assert s < e == s+3409 < primes[0] < f(s, primes[0], primes[2])
    assert gcd(e, prod(primes)) == 1
    assert s % 25 == 0 and a % 5 == 2
    print('formal S, prime triple, e, F', s, primes, e, f(s, primes[0], primes[2]))

s = 22021
limit = 9*s+4
mask = bytearray([1])*(limit+1)
mask[0:2] = bytes(2)
for d in range(2, isqrt(limit)+1):
    if mask[d]:
        mask[d*d::d] = bytes((limit-d*d)//d+1)
all_primes = [i for i in range(2,limit+1) if mask[i]]
retained = 0
candidates = []
for p in all_primes:
    if not s < p <= 3*s+1:
        continue
    pair_sum = 9*s+4-p
    smallest_span = ceiling(pair_sum-2*p, 2)
    upper = p*ceiling(p-s-1, smallest_span)
    lower4 = 4*s*(1+p)*(1+pair_sum) - (p-s)*pair_sum**2
    if lower4 >= 4*upper:
        continue
    retained += 1
    for u in range(p+2, ceiling(pair_sum,2), 2):
        z = pair_sum-u
        if not (mask[u] and mask[z]):
            continue
        e = actual(s,(p,u,z))
        if 0 < e < f(s,p,z):
            candidates.append((p,u,z,e))
assert not candidates
print('known core 3003^2, X=4: retained least primes', retained,
      'positive targets strictly below fringe',len(candidates))

eligible45 = []
for v in range(45):
    for a in range(45):
        b = 4-6*v
        triple_s = 2*a*(a+b)+24*v*v-29*v+4
        if triple_s % 3:
            continue
        u = triple_s+2*v
        residues = [(u-a)%45,u%45,(u+a+b)%45]
        if any(gcd(q,45)>1 for q in residues):
            continue
        pos = [q for q in residues if q%3==1]
        neg = [q for q in residues if q%3==2]
        if len(pos)==2 and len(neg)==1 and pos[0]==pos[1]:
            if (2*pos[0]-neg[0])%45==0 or (pos[0]-2*neg[0])%45==0:
                eligible45.append((v,a))
assert len(eligible45) == 9
possible_v = {v for v,a in eligible45}
assert max(v for v in range(-180,0) if v%4==1 and v%45 in possible_v)==-55
print('modulo 45 pairs using director residue restriction',eligible45)

coins25 = [(0,6,1),(0,1,1),(0,1,6),(1,1,5),(1,1,0)]
v = -7
for a in range(25):
    triple_s = 2*a*(a+46)+1383
    u = triple_s-14
    bases = [u-a,u,u+a+46]
    if all(q%5 for q in bases):
        assert a%5==2 and triple_s%25==0
        weights = coins25[a//5]
        assert 0 < 3*sum(weights) < 25
        assert sum(coin*q for coin,q in zip(weights,bases))%25==0
print('fractional shifts for 5|K at v=-7 verified',coins25)
