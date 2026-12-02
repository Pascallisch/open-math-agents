"""Check 2,015,000 <= p < 2,050,000, including near-pole ranges. See distinct-bridge.md."""
import json
import sys
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, prod
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from check_distinct_next import M, S, verify
from check_factor_bound import integer_pairs


def factored_ranges():
    data = json.loads((here / 'distinct-bridge-factors.json').read_text())
    proofs = data['prime_proofs']

    @lru_cache(None)
    def verify_prime(p):
        if p < 10**6:
            assert p >= 2 and all(p % q for q in range(2, isqrt(p) + 1))
            return
        witness, factors = proofs[str(p)]
        assert prod(factors) == p - 1 and pow(witness, p - 1, p) == 1
        for q in set(factors):
            assert 1 < q < p
            verify_prime(q)
            assert pow(witness, (p - 1) // q, p) != 1

    verified = set()
    for w, d, low, high, factors in data['ranges']:
        assert gcd(w, d) == 10
        a, b = w // 10, d // 10
        constant = a * (a + b) - b
        assert prod(factors) == constant
        divisors = [1]
        for prime, exponent in Counter(factors).items():
            verify_prime(prime)
            divisors = [x * prime**j for x in divisors for j in range(exponent + 1)]
        for x in divisors:
            y = constant // x
            if x >= y:
                continue
            r, rem_r = divmod(a + x, b)
            s, rem_s = divmod(a + y, b)
            assert rem_r or rem_s or r % 2 == 0 or s % 2 == 0 or not low <= r <= high
        verified.add((w, d, low, high))
    assert len(verified) == len(data['ranges']) == 11
    return verified


def check_size_bound():
    cutoff = 2015000
    augmented_deficit = 2 * M - S + 10
    assert S < augmented_deficit * cutoff < 4 * S
    numerator = 27 * M * cutoff**4 * S**3
    denominator = (augmented_deficit * cutoff - S)**3
    assert numerator // denominator == 62265410833202271696782816124617157559513


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('lower', nargs='?', type=int, default=2015000)
    parser.add_argument('upper', nargs='?', type=int, default=2050000)
    parser.add_argument('--native', type=Path, default=here / 'check_distinct_jumps')
    args = parser.parse_args()
    assert 2015000 <= args.lower < args.upper <= 2050000
    check_size_bound()
    certified = factored_ranges()
    seen = set()

    def check_wide(p, q, counts):
        """Check every final pair for this prefix with arbitrary-precision integers."""
        w = S * (p + 1) * (q + 1)
        d = 2 * M * p * q - w
        assert d > 0 and w // d + 1 > 2**29
        counts['wide'] += 1
        if 10 % gcd(w, d):
            return
        low = max(q + 1, w // d + 1)
        high = (w + isqrt(w * (w + d) - 1)) // d
        if low > high:
            return
        key = w, d, low, high
        if key in certified:
            seen.add(key)
            counts['factored_wide'] += 1
        else:
            assert not any(integer_pairs(w, d, low, high, 10)), (p, q)
            counts['exact_wide'] += 1

    total = Counter()
    for start in range(args.lower, args.upper, 5000):
        stop = min(args.upper, start + 5000)
        counts = verify(start, stop, args.native, offset=4096, wide_check=check_wide)
        total.update(counts)
        print(start, stop, dict(counts), flush=True)
    if (args.lower, args.upper) == (2015000, 2050000):
        assert seen == certified
        expected = dict(primes=2396, gcd10=1310, narrow_pairs=94565313, near_odd=47163409,
                        pair_products=11994844525, far_products=91052, far_first_factors=2139,
                        wide=40285, exact_wide=40274, factored_wide=11)
        assert total == expected
    print('Total', dict(total))
