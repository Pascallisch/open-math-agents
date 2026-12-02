"""Verify penultimate deficiency bounds for the 5-free eleven-prime equation.

Requires python-flint. FLINT proposes factors. All conclusions are checked
with integer arithmetic, including primality certificates for every factor.
"""
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, prod

from flint import fmpz


M = 49_766_871
SIGMA = 99_532_800
LIMITS = {105667: 165587, 105673: 104887, 105683: 50000,
          105691: 50000, 105701: 50000}


def sieve(limit):
    prime = bytearray([1]) * (limit + 1)
    prime[:2] = bytes(2)
    for number in range(2, isqrt(limit) + 1):
        if prime[number]:
            first = number * number
            prime[first::number] = bytes((limit - first) // number + 1)
    return prime


SMALL_PRIME = sieve(220000)


def complete_factorization(n):
    factors = [(int(p), int(e)) for p, e in fmpz(n).factor()]
    assert len({p for p, _ in factors}) == len(factors)
    assert all(e >= 1 and certified_prime(p) for p, e in factors)
    assert prod(p**e for p, e in factors) == n
    return factors


@lru_cache(maxsize=None)
def certified_prime(n):
    if n < len(SMALL_PRIME):
        return n >= 2 and bool(SMALL_PRIME[n])
    # Search for an element of order n-1. It certifies primality because
    # no composite n has n-1 units. This function receives proposed primes.
    factors = complete_factorization(n - 1)
    for base in range(2, n):
        if pow(base, n - 1, n) != 1:
            continue
        if all(pow(base, (n - 1) // p, n) != 1 for p, _ in factors):
            return True
    return False


def is_prime(n):
    if fmpz(n).is_prime():
        return certified_prime(n)
    factors = complete_factorization(n)
    assert len(factors) > 1 or factors[0][1] > 1
    return False


def divisors(n):
    values = [1]
    for p, exponent in complete_factorization(n):
        powers = [p**i for i in range(exponent + 1)]
        values = [v * power for v in values for power in powers]
    return values


def examine(p, h, counts, prefixes):
    a, z = M * p // 3, SIGMA * (p + 1) // 6
    d = a - z
    assert d > 0 and gcd(a, z) == 1
    if gcd(h, a * z) != 1:
        return
    counts['factorizations'] += 1
    k = z * a + d * h
    factors = divisors(k)
    counts['divisors'] += len(factors)
    for x in factors:
        if x * x >= k:
            continue
        q, mod_q = divmod(x + z, d)
        if mod_q or q <= p:
            continue
        r, mod_r = divmod(k // x + z, d)
        assert mod_r == 0 and q < r
        assert a * q * r - z * (q + 1) * (r + 1) == h
        counts['integral pairs'] += 1
        if not (is_prime(q) and is_prime(r)):
            continue
        s, remainder = divmod(z * (q + 1) * (r + 1) - 1, h)
        prefixes.append((p, q, r, h, remainder))
        if remainder == 0 and s > r and is_prime(s):
            raise ValueError(f'Prime solution: {(p, q, r, s)}, n={M * p * q * r * s}')


def main():
    assert M == 3 * 7 * 11 * 17 * 19 * 23 * 29
    assert SIGMA == prod(p + 1 for p in [3, 7, 11, 17, 19, 23, 29])
    eligible = [p for p in range(105667, 219984) if SMALL_PRIME[p]
                and gcd(M * p // 3, SIGMA * (p + 1) // 6) == 1]
    assert len(eligible) == 5861 and eligible[:5] == list(LIMITS)
    counts, prefixes = Counter(), []
    for p in eligible:
        for h in range(1, 47):
            examine(p, h, counts, prefixes)
    assert (counts['factorizations'], counts['divisors'], counts['integral pairs']) == (34036, 358108, 0)
    assert not prefixes
    print('All eligible p, 1 <= h <= 46:', dict(counts), flush=True)
    expected = {105667: (28332, 304984, 134), 105673: (17948, 193044, 36),
                105683: (8559, 89948, 12), 105691: (8559, 89532, 6),
                105701: (8407, 90216, 6)}
    for p, limit in LIMITS.items():
        counts = Counter()
        for h in range(1, limit + 1):
            examine(p, h, counts, prefixes)
        got = (counts['factorizations'], counts['divisors'], counts['integral pairs'])
        assert got == expected[p], (p, got)
        print('First prime', p, 'maximum h', limit, dict(counts), flush=True)
    assert prefixes == [
        (105667, 1907405161, 136141563288953693, 165587, 32960),
        (105673, 941974279, 177901540876573, 104887, 35972),
    ]
    print('Prime prefixes (p, q, r, h, terminal remainder):', prefixes)
    print('No solutions in these ranges.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Required exact checks use assertions. Enable them.')
    main()
