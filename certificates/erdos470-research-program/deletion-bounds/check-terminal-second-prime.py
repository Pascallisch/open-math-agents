"""Exact divisor and digit-column tests for terminal-second-prime.md."""

from itertools import combinations, product
from math import isqrt, prod


def divisors(factors):
    return sorted(prod(p**i for (p, _), i in zip(factors, es)) for es in product(*(range(e + 1) for _, e in factors)))


def prime(n):
    return n > 1 and all(n % i for i in range(2, isqrt(n) + 1))


def bits(coins, limit=None):
    result = 1
    mask = (1 << (limit + 1)) - 1 if limit is not None else None
    for coin in coins:
        if limit is None or coin <= limit:
            result |= result << coin
            if mask is not None:
                result &= mask
    return result


def present(reach, value):
    return value >= 0 and bool((reach >> value) & 1)


def represented_excess(factors):
    ds = divisors(factors)
    E = sum(ds) - 2 * ds[-1]
    assert 0 < E < ds[-1]
    return present(bits(ds[:-1], E), E)


W, p = 136, 127
ds = divisors([(2, 3), (17, 1)])
S = sum(ds)
D = bits(ds)
holes = [n for n in range(S + 1) if not present(D, n)]
assert holes == list(range(16, 255, 17))
B = W * p
factors = [(2, 3), (17, 1), (p, 1)]
assert B == 17272 and not represented_excess(factors)
E = S * (p + 1) - 2 * B
assert E == 16 and present(D, E + 1)
M = 3 * len(holes) + 1
primes = [r for r in range(p + 1, p * S // M + 1) if prime(r)]
for r in primes:
    hits = [t for t in range(1, M + 1) if all(present(D, v) for v in (E + t, r * t % p, r * t // p))]
    assert hits and represented_excess([*factors, (r, 1)])
print('Actual weird B', B, 'base misses', holes, '; all', len(primes), 'primes in (127,745] give semiperfect products.')

ds_B = divisors(factors)
SB = sum(ds_B)
full_B = bits(ds_B)
holes_B = [n for n in range(SB + 1) if not present(full_B, n)]
assert SB == 34560 and len(holes_B) == 194
missing_primes = [n for n in holes_B if 2 * n > SB and prime(n)]
assert missing_primes == [23833, 28151, 30259, 30293, 32503]
for r in missing_primes:
    assert not represented_excess([*factors, (r, 1)])
assert prime(17291) and present(full_B, 17291) and represented_excess([*factors, (17291, 1)])
assert prime(34583) and not represented_excess([*factors, (34583, 1)])
print('Actual upper-half missing primes:', missing_primes, '; semiperfect second prime 17291, weird second prime above total 34583.')

# These W values test the exact allowed fringe model only; their prescribed
# deficiencies do not describe their true divisor sums.
F = {2, 7, 11, 22}
profiles = 0
for d, W, limit in [(1, 2025, 612), (2, 675, 649)]:
    s = W - d
    p = W + (2 if d == 1 else -2)
    assert prime(p)
    S = W + s
    missed_counts = []
    for size in range(4):
        for optional in combinations([7, 11, 22], size):
            low = {2, *optional}
            missing = low | {s - f for f in low}
            proper = ((1 << (s + 1)) - 1) ^ sum(1 << f for f in missing)
            full = proper | (proper << W)
            count = 0
            for x in range(p):
                digits = [i for i in range((S - x) // p + 1) if present(full, x + i * p)]
                assert digits
                column = 0
                for i in digits:
                    column |= full << i
                count += S + (S - x) // p + 1 - column.bit_count()
            assert count <= limit
            missed_counts.append(count)
            profiles += 1
    print('Abstract d', d, 'eight profile counts of full Wp omissions:', missed_counts, 'bound', limit)
print('All', profiles, 'full-residue models distinguished from genuine even controls.')
