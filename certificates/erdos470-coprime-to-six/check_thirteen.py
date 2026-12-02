"""Verify the thirteen-factor exclusion and the prefix criterion in README.md.

Run python3 check_thirteen.py in the same directory as check_twelve.py.
The prefix criterion covers all continuations starting with a new prime.
A continuation that repeats the current largest prime is visited separately.
"""

from collections import Counter
from functools import lru_cache
from itertools import groupby
from math import gcd, isqrt

from check_twelve import adjoin, covered_by_fang, next_prime


def divisors(factors):
    values = [1]
    for p, group in groupby(factors):
        powers = [p**i for i in range(1 + len(list(group)))]
        values = [d * power for d in values for power in powers]
    return sorted(values)


@lru_cache(4096)
def profile(factors):
    """Certify [L,T-L] for the proper divisors and return L and the ordering gap."""
    total, bits, gap = 0, 1, 0
    margin = None
    for d in divisors(factors)[:-1]:
        gap = max(gap, d - total)
        if margin is None:
            if total + d > 50000:
                return None
            bits |= bits << d
            total += d
            if total >= 1000:
                # Symmetry of subset sums gives the upper half of the interval.
                missing = ((1 << (total // 2 + 1)) - 1) & ~bits
                low = max(1, missing.bit_length())
                if 2 * low + d < total:
                    margin = low
        else:
            if d > total - 2 * margin + 1:
                return None
            total += d
    return None if margin is None else (margin, gap)


@lru_cache(4096)
def small_holes(seed, margin):
    bits = 1
    for d in divisors(seed):
        if d >= margin:
            break
        bits |= bits << d
    return tuple(e for e in range(1, margin) if not (bits >> e) & 1)


def covers_new_tail(factors, m, s, remaining):
    total = s - m
    common = gcd(s, 2 * m)
    if len(factors) < 4 or 2 * remaining * m * 4 > common * total:
        return False
    result = profile(factors)
    if result is None:
        return False
    margin, gap = result
    return (2 * remaining * m * gap <= common * (total - 2 * margin + 1)
            and (total - margin) * (factors[-1] + 1) >= s
            and all(e % common for e in small_holes(factors[:7], margin)))


def certify_range(factors, m, s, p_bounds, q_max, n_upper, e_upper, counts):
    if covered_by_fang(n_upper, e_upper):
        return
    margin, gap = profile(factors)
    total = s - m
    if p_bounds is None:
        smallest_q = factors[-1] + 1
    else:
        low, high = p_bounds
        assert high * gap <= total - 2 * margin + 1
        total *= low + 1
        smallest_q = low + 1
    assert q_max * gap <= total - 2 * margin + 1
    assert e_upper <= total * (smallest_q + 1) - margin
    counts["terminal_intervals"] += 1
    if n_upper < 10**28:
        assert margin <= 10**14
        return

    common = gcd(s, 2 * m)
    deficit = 2 * m - s
    for e in small_holes(factors[:7], margin):
        if e % common:
            continue
        if p_bounds is None:
            q, remainder = divmod(s - e, deficit)
            assert remainder or not smallest_q <= q <= q_max
        else:
            # Every possible p is odd. Abundance at excess e determines q.
            for p in range(low, high + 1, 2):
                q, remainder = divmod(s * (p + 1) - e, deficit * p - s)
                assert remainder or not p < q <= q_max
        counts["individual_excess_checks"] += 1


def distinct_or_square(factors, m, s, counts):
    last = factors[-1]
    deficit = 2 * m - s
    p = s // deficit + 1
    excess = s * (p + 1) - deficit * p * p
    if p > last and excess > 0 and not covered_by_fang(m * p * p, excess):
        # Check the only integer possible for a repeated new final prime,
        # including the harmless possibility that this integer is composite.
        margin, gap = profile(factors)
        total = s - m
        assert p * gap <= total - 2 * margin + 1
        assert excess <= (p + 1) * total - margin
        assert excess >= margin or excess not in small_holes(factors[:7], margin)
        counts["terminal_squares"] += 1

    lower_excluded = max(last, s // deficit)
    low = lower_excluded + 1 + lower_excluded % 2
    high = (s + isqrt(s * (s + deficit) - 1)) // deficit
    if low <= high:
        def upper(x):
            return m * s * x * (x + 1) // (deficit * x - s)

        q_max = (s * (low + 1) - 1) // (deficit * low - s)
        certify_range(factors, m, s, (low, high), q_max,
                      max(upper(low), upper(high)), s * (high + 1), counts)


def visit(factors, m, s, remaining, counts):
    assert s < 2 * m
    if factors:
        last = factors[-1]
        if s * (last + 1)**remaining <= 2 * m * last**remaining:
            return
        # This branch is separate because the prefix criterion requires
        # every prime in the remaining cofactor to be new to the prefix.
        v, w = m * last, adjoin(factors, s, last)
        if remaining > 1 and w < 2 * v:
            visit(factors + (last,), v, w, remaining - 1, counts)
        elif remaining == 1 and w > 2 * v and not covered_by_fang(v, w - 2 * v):
            full = factors + (last,)
            margin, _ = profile(full)
            excess = w - 2 * v
            assert excess <= w - v - margin
            assert excess >= margin or excess not in small_holes(full[:7], margin)

        if covers_new_tail(factors, m, s, remaining):
            counts["prefix_certificates"] += 1
            return
        if remaining == 1:
            deficit = 2 * m - s
            q_max = (s - 1) // deficit
            if q_max > last:
                certify_range(factors, m, s, None, q_max, m * q_max,
                              s - deficit * (last + 1), counts)
            return
        if remaining == 2:
            distinct_or_square(factors, m, s, counts)
            return
        p = next_prime(last)
    else:
        p = 5
    while s * (p + 1)**remaining > 2 * m * p**remaining:
        v, w = m * p, s * (p + 1)
        if w < 2 * v:
            visit(factors + (p,), v, w, remaining - 1, counts)
        p = next_prime(p)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert 6**2 < 2 * 5**2
    for k in range(3, 14):
        counts = Counter()
        visit((), 1, 1, k, counts)
        print(k, dict(counts), flush=True)
