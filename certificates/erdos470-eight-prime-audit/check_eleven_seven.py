"""Verify that an odd weird number with eleven total prime factors is divisible by 7."""

from bisect import bisect_left, bisect_right
from collections import Counter
from functools import lru_cache
import json
from math import gcd, isqrt, prod
from pathlib import Path
import sys

certificate_dir = Path(__file__).resolve().parent
sys.path.insert(0, str(certificate_dir))
sys.path.insert(0, str(certificate_dir.parent / 'erdos470-coprime-to-six'))
from check_distinct_range import prime_list
from check_eleven_no7 import RETAINED, visit
from check_factor_bound import integer_pairs
from check_minimum_seven import largest_abundancy
from check_nine_blocks import nextprime

EXCESS = 30
FANG_LIMIT = 10**28


def certified_wide_factors():
    data = json.loads(Path(__file__).with_name('eleven-seven-factors.json').read_text())
    proofs = {p: (witness, factors) for p, witness, factors in data['prime_proofs']}

    @lru_cache(None)
    def prove_prime(p):
        if p < 10**6:
            assert p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))
            return
        witness, factors = proofs[p]
        assert all(1 < q < p for q in factors) and prod(factors) == p - 1
        assert pow(witness, p - 1, p) == 1
        for q in set(factors):
            prove_prime(q)
            assert gcd(pow(witness, (p - 1) // q, p) - 1, p) == 1

    result = {}
    for k, factors in data['factorizations']:
        assert prod(factors) == k and k not in result
        for p in set(factors):
            prove_prime(p)
        result[k] = factors
    return result


def qualifying_pairs(sigma, deficit, low, high, factors, stats, used):
    common = gcd(sigma, deficit)
    s, d, e = sigma // common, deficit // common, EXCESS // common
    split = min(high + 1, low + max(1, (s // d) // isqrt(d)))
    workload = split - low
    if split <= high:
        def sum_bound(x):
            return x + (s * (x + 1) - e) // (d * x - s)

        workload += max(0, max(sum_bound(split), sum_bound(high)) - 2 * split) // d + 1
    if workload < 100000:
        stats['scanned pair equations'] += 1
        yield from integer_pairs(sigma, deficit, low, high, EXCESS)
        return
    k = s * (s + d) - d * e
    used.add(k)
    stats['factored pair equations'] += 1
    divisors = [1]
    for prime, exponent in Counter(factors[k]).items():
        divisors = [v * prime**j for v in divisors for j in range(exponent + 1)]
    for a in divisors:
        b = k // a
        if a >= b:
            continue
        p, rem_p = divmod(a + s, d)
        q, rem_q = divmod(b + s, d)
        if rem_p == rem_q == 0 and low <= p <= high:
            yield p, q


def check_two(m, sigma, deficit, last, factors, stats, used):
    p = sigma // deficit + 1
    if p > last and p != 29 and m * p**2 >= FANG_LIMIT:
        assert sigma * (p + 1) - deficit * p**2 != EXCESS, (m, p, p)
    low = max(last, sigma // deficit) + 1
    high = (sigma + isqrt(sigma * (sigma + deficit) - deficit * EXCESS)) // deficit
    if high < low:
        return

    # On the sorted p<q interval m*sigma*p*(p+1)/(D*p-sigma) decreases.
    # Solving its size inequality against Fang's limit clips the p interval.
    def size_test(p):
        return m * sigma * p * (p + 1) - FANG_LIMIT * (deficit * p - sigma)

    if size_test(low) < 0:
        return
    if size_test(high) < 0:
        a = m * sigma
        b = deficit * FANG_LIMIT - a
        discriminant = b*b - 4*a*sigma*FANG_LIMIT
        root = isqrt(discriminant)
        high = (b - root - int(root*root != discriminant)) // (2*a)
    if high >= low:
        for p, q in qualifying_pairs(sigma, deficit, low, high, factors, stats, used):
            assert p == 29 or q == 29 or m * p * q < FANG_LIMIT, (m, p, q)


def exact_search(blocks, m, sigma, remaining, primes, factors, stats, used):
    deficit = 2*m - sigma
    assert deficit > 0
    if EXCESS % gcd(2*m, sigma) or len(blocks) + remaining < 9:
        return
    last = blocks[-1][0]
    if remaining > 2:
        num, den = largest_abundancy(nextprime(last), remaining)
        if sigma * num <= 2*m*den:
            return
    k = (last + 1)**(remaining - 1)
    j = (last + 2)**(remaining - 1)
    h = 2*m*k - sigma*j
    if h > 0 and m*sigma*j*k < FANG_LIMIT*h:
        return
    stats[f'{remaining} factors remaining'] += 1
    if remaining == 1:
        q, rem = divmod(sigma - EXCESS, deficit)
        assert rem or q <= last or q == 29 or m*q < FANG_LIMIT, (m, q)
        return
    if remaining == 2:
        check_two(m, sigma, deficit, last, factors, stats, used)
        return

    low = max(last, sigma // deficit) + 1
    lo, hi = low, 2*remaining*m // deficit + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if sigma*(mid + 1)**remaining > 2*m*mid**remaining:
            lo = mid + 1
        else:
            hi = mid
    high = lo - 1
    if high < low:
        return
    # This is checked for every visited prefix so the sieve never truncates a range.
    assert high <= 10**7
    for p in primes[bisect_left(primes, low):bisect_right(primes, high)]:
        if p == 29:
            continue
        power = geometric = 1
        for a in range(1, remaining + 1):
            power *= p
            geometric += power
            v, t = m*power, sigma*geometric
            if t >= 2*v:
                if a == remaining:
                    assert t - 2*v != EXCESS or v < FANG_LIMIT, (blocks, p, a)
                break
            if a < remaining and len(blocks) + 1 + remaining - a >= 9:
                exact_search(blocks + ((p, a),), v, t, remaining - a, primes, factors, stats, used)


def verify():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    general, exact = Counter(), Counter()
    primes = prime_list(10**7)
    factors = certified_wide_factors()
    used = set()
    classes = Counter()
    for blocks in sorted(RETAINED):
        count = sum(a for _, a in blocks)
        remaining = 11 - count
        if len(blocks) + remaining < 9:
            classes['excluded by distinct count'] += 1
            continue
        m = prod(p**a for p, a in blocks)
        sigma = prod((p**(a + 1) - 1) // (p - 1) for p, a in blocks)
        assert sigma % 4 == 0
        prescribed = blocks[3][0] == 19

        def eligible(e):
            return e > 0 and e % 4 == 2 and (not prescribed or e != EXCESS)

        visit(blocks, m, sigma, remaining, general, set(), frozenset(), eligible)
        if prescribed:
            exact_search(blocks, m, sigma, remaining, primes, factors, exact, used)
            classes['prescribed excess'] += 1
        else:
            classes['all excesses excluded by intervals'] += 1
    assert classes == {'excluded by distinct count': 8, 'prescribed excess': 4,
                       'all excesses excluded by intervals': 10}
    assert used == set(factors)
    print('Prefix classes', dict(classes))
    print('Interval checks', dict(sorted(general.items())))
    print('Excess-30 checks', dict(sorted(exact.items())))


if __name__ == '__main__':
    verify()
