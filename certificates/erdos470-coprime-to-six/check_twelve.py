"""Verify the twelve-factor exclusion for weird numbers coprime to 6.

Run python3 -I check_twelve.py with assertions enabled. See README.md for
the argument and the two published size/excess bounds used by this check.
"""

from collections import Counter
from functools import lru_cache
from itertools import groupby
from math import gcd, isqrt, prod


@lru_cache(None)
def next_prime(p):
    candidate = p + 1 + p % 2
    while any(candidate % d == 0 for d in range(3, isqrt(candidate) + 1, 2)):
        candidate += 2
    return candidate


def adjoin(factors, sigma, p):
    previous = 1
    for factor in reversed(factors):
        if factor != p:
            break
        previous = p * previous + 1
    assert sigma % previous == 0
    return sigma // previous * (p * previous + 1)


def covered_by_fang(n_upper, excess_upper):
    return n_upper < 10**21 or (n_upper < 10**28 and excess_upper < 10**14)


def certify_range(factors, m, s, p_range, q_upper, n_upper, excess_upper, counts):
    if covered_by_fang(n_upper, excess_upper):
        return
    divisors = [1]
    for p, group in groupby(factors):
        powers = [p**i for i in range(1 + len(list(group)))]
        divisors = [d * power for d in divisors for power in powers]
    divisors.sort()
    assert divisors[-1] == m
    total, bits = 0, 1
    margin, gap = 28, 4
    for d in divisors[:-1]:
        assert d - total <= gap
        if total < 1000:
            bits |= bits << d
            if total + d >= 1000:
                assert all(bits >> i & 1 for i in range(margin, total + d - margin + 1))
        else:
            assert d <= total - 2 * margin + 1
        total += d
    assert total == s - m and total >= 1000

    if p_range is None:
        q_lower = factors[-1] + 1
    else:
        low, high = p_range
        assert high * gap <= total - 2 * margin + 1
        total *= low + 1
        q_lower = low + 1
    assert q_upper * gap <= total - 2 * margin + 1
    assert excess_upper <= total * (q_lower + 1) - margin
    if n_upper >= 10**28:
        # Every new prime is coprime to m. Both sigma(n) and 2n are
        # multiples of gcd(sigma(m), 2m), and the excess is positive.
        assert gcd(s, 2*m) >= margin
        counts["outside_size_bound"] += 1
    else:
        assert margin <= 10**14  # smaller excesses are covered by Fang
    counts["interval_ranges"] += 1


def final_two(factors, m, s, counts):
    last = factors[-1]
    deficit = 2*m - s
    v, w = m * last, adjoin(factors, s, last)
    if w < 2*v:
        # The penultimate prime repeats the previous prime.
        longer = factors + (last,)
        n = v * last
        excess = adjoin(longer, w, last) - 2*n
        if excess > 0:
            assert covered_by_fang(n, excess)
        d = 2*v - w
        q_upper = (w - 1) // d
        if q_upper > last:
            certify_range(longer, v, w, None, q_upper, v*q_upper, w - d*(last + 1), counts)

    # Two copies of a prime new to m. The only possible integer satisfies
    # S/D < p < S/D+1, from deficiency of mp and abundance of mp².
    p = s // deficit + 1
    excess = s*(p + 1) - deficit*p*p
    if p > last and excess > 0:
        assert covered_by_fang(m*p*p, excess)

    # Two distinct new primes. A convex function bounds n across the
    # full interval. The upper bound on the last prime decreases with p.
    low = next_prime(max(last, s // deficit))
    high = (s + isqrt(s*(s + deficit) - 1)) // deficit
    if low <= high:
        def bound(x):
            return m*s*x*(x + 1) // (deficit*x - s)

        q_upper = (s*(low + 1) - 1) // (deficit*low - s)
        certify_range(factors, m, s, (low, high), q_upper,
                      max(bound(low), bound(high)), s*(high + 1), counts)


def visit(factors, m, s, remaining, counts):
    assert 2*m > s
    if remaining == 2:
        counts["prefixes"] += 1
        final_two(factors, m, s, counts)
        return
    p = factors[-1] if factors else 5
    while s*(p + 1)**remaining > 2*m*p**remaining:
        next_s = adjoin(factors, s, p)
        if next_s < 2*m*p:
            visit(factors + (p,), m*p, next_s, remaining - 1, counts)
        p = next_prime(p)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert 6**2 < 2 * 5**2
    for k in range(3, 13):
        counts = Counter()
        visit((), 1, 1, k, counts)
        print(k, dict(counts))
