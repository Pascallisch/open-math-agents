"""Exact finite coefficient and small-divisor test for the two-complement formula."""
from itertools import combinations
from math import isqrt

LIMIT = 296
MASK = (1 << (LIMIT + 1)) - 1

def small_primes():
    return [r for r in range(5, LIMIT + 1) if all(r % d for d in range(2, isqrt(r) + 1))]

def divisors(primes, exponent_cap):
    ds = [1]
    for r in primes:
        latest = list(ds)
        power = r
        exponent = 1
        while power <= LIMIT and (exponent_cap is None or exponent <= exponent_cap):
            ds.extend(power*d for d in latest if power*d <= LIMIT)
            power *= r
            exponent += 1
    return sorted(ds)

def packet(coins):
    sums = 1
    for d in coins:
        sums |= (sums << d) & MASK
    available = [u for u in range(29) if (sums >> u) & 1]
    for u in available:
        for v in range(25):
            targets = [u,v,224-8*u,296-4*u-8*v,4*v-3*u-4,72-3*v]
            if min(targets)>=0 and all((sums >> t) & 1 for t in targets):
                return u,v
    return None

def supports():
    primes=small_primes()
    yield ()
    yield from ((r,) for r in primes)
    yield from combinations(primes,2)

for cap in [2,None]:
    results = {s:found for s in supports() if (found:=packet(divisors(s,cap))) is not None}
    assert set(results)=={(5,7),(5,11)}
    print('exponent cap',cap,'successful prime supports and first (u,v)',results)

from fractions import Fraction
from math import prod
for eligible, lower_h in [
    ([7,11,13,17,19,23,29,31,37,41,43,47,53,59],5929),
    ([5,13,17,19,23,29,31,37,41,43,47,53,59,61],4225),
]:
    assert len(set(eligible))==14
    saturation=prod(Fraction(r,r-1) for r in eligible)
    assert saturation < 2-Fraction(3,lower_h)
    print('14-base upper bound',saturation,'below actual index lower bound',2-Fraction(3,lower_h))
