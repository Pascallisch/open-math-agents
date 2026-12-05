"""Compare the gap-and-valuation criterion with independent first crossings."""
from collections import Counter
from math import isqrt

LIMIT = 50000
F = 23
div = [[] for _ in range(LIMIT+1)]
for i in range(1,LIMIT//3+1,2):
    for h in range(3*i,LIMIT+1,2*i):
        div[h].append(i)
def prime_factors(n):
    factors = []
    p = 2
    while p*p <= n:
        if n%p == 0:
            factors.append(p)
            while n%p == 0:
                n //= p
        p = 3 if p==2 else p+2
    if n>1:
        factors.append(n)
    return factors

prime = bytearray([1])*(2*LIMIT+1)
prime[:2] = bytes(2)
for i in range(2,isqrt(2*LIMIT)+1):
    if prime[i]:
        prime[i*i::i] = bytes(len(prime[i*i::i]))
counts = Counter()
gaps_by_sieve, gaps_by_crossing = [], []
for h in range(3,LIMIT+1,2):
    s = sum(div[h])
    S, d = h+s, h-s
    if d<=0 or s < 2*F:
        continue
    # Max-gap bound from each proper divisor and the sum of smaller divisors.
    partial, delta = 0, 1
    for v in div[h]:
        delta = max(delta, v-partial)
        partial += v
    if delta*(2*h-1) > d*(s-2*F+1):
        continue
    B = 1
    for v in div[h]:
        B |= B<<v
    width = s-2*F+1
    mask = (1<<width)-1
    if (B>>F)&mask != mask:
        continue
    counts['qualified cores'] += 1
    if h%15:
        counts['qualified cores indivisible by 15'] += 1
    gaps = [g for g in range(1,F) if not (B>>g)&1]
    for g in gaps:
        for q in prime_factors(S-g):
            if q==2 or h%q==0:
                continue
            n = S+(q-1)*g
            e = 0
            while n%q == 0:
                e += 1
                n //= q
            if n == 2*h-d*q:
                gaps_by_sieve.append((h,q,e,g))
    for q in range(3,(2*h-1)//d+1,2):
        if h%q==0 or not prime[q]:
            continue
        e, E = 0, -d
        while E < 0:
            e += 1
            E = S+q*E
        counts['crossings'] += 1
        counts['control maximum exponent'] = max(counts['control maximum exponent'],e)
        if E in gaps:
            gaps_by_crossing.append((h,q,e,E))
assert sorted(gaps_by_crossing)==sorted(gaps_by_sieve)
print(sorted(counts.items()))
print('small missing H-row targets',gaps_by_sieve)
assert gaps_by_sieve == [(31941,11,1,18)]
assert 31941%7==0 and 18==7+11
print('31941 * 11: distinct proper divisors 7 and 11 represent excess 18.')
