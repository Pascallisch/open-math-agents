"""Exclude all odd weird numbers with at most nine prime factors, with multiplicity."""

import sys
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "erdos470-coprime-to-six"))
from check_factor_bound import divisors, small_holes
from check_twelve import adjoin, covered_by_fang, next_prime


@lru_cache(4096)
def profile(factors):
    """Return a verified interval margin and gap for the sorted proper divisors."""
    entries = divisors(factors)[:-1]
    totals = [0]
    gap = 0
    for d in entries:
        gap = max(gap, d - totals[-1])
        totals.append(totals[-1] + d)

    # Largest margin that permits every remaining divisor to extend the interval.
    limits = [totals[-1]] * (len(entries) + 1)
    for i in reversed(range(len(entries))):
        limits[i] = min(limits[i + 1], (totals[i] - entries[i] + 1) // 2)

    bits = 1
    for i, d in enumerate(entries, 1):
        total = totals[i]
        if total > 10**6:
            return None
        bits |= bits << d
        if limits[i] < 1:
            continue
        missing = ((1 << (total // 2 + 1)) - 1) & ~bits
        margin = max(1, missing.bit_length())
        if 2 * margin <= total and margin <= limits[i]:
            return margin, gap
    return None


def covered_fresh_primes(factors, m, s, remaining, counts):
    """Return None to exclude all fresh continuations, or an inclusive cutoff."""
    total = s - m
    common = gcd(2 * m, s)
    last = factors[-1]
    standard_possible = len(factors) >= 4 and common * total >= 4 * remaining * m
    interleaving_possible = common * total >= 2 * (remaining - 1) * m
    if not (standard_possible or interleaving_possible):
        return last
    result = profile(factors)
    if result is None:
        return last
    margin, gap = result
    cap = total - 2 * margin + 1
    if any(e % common == 0 for e in small_holes(factors[:7], margin)):
        return last

    if (standard_possible and common * cap >= 2 * remaining * m * gap
            and (total - margin) * (last + 1) >= s):
        counts["standard_prefixes"] += 1
        return None

    deficit = 2 * m - s
    if (gap <= 2 and gap * (deficit + 2 * margin - 1) <= cap
            and (last + 1) * cap >= m and common * cap >= 2 * (remaining - 1) * m):
        if deficit * cap >= 2 * remaining * m:
            counts["interleaved_prefixes"] += 1
            return None
        counts["partial_interleaved_prefixes"] += 1
        return max(last, cap)
    return last


def max_first_exception(factors, m, s, remaining):
    """Bound the exceptional first prime by testing the exact second-prefix deficit."""
    total = s - m
    common = gcd(s, 2 * m)
    deficit = 2 * m - s
    if min(common * total - 2 * (remaining - 2) * m, deficit * total - 2 * remaining * m) < 0:
        return None
    result = profile(factors)
    if result is None:
        return None
    margin, gap = result
    width = total - 2 * margin + 1
    # Use the conservative gap-at-most-two interleaving rule in this replay.
    if (gap > 2 or gap * (deficit + 2 * margin - 1) > width
            or (factors[-1] + 1) * width < m
            or deficit * width < 2 * remaining * m
            or common * width < 2 * (remaining - 2) * m
            or any(e % common == 0 for e in small_holes(factors[:7], margin))):
        return None
    # (Dp-S) * width < 2(remaining-1)m is necessary for an uncaught prime.
    return (s * width + 2 * (remaining - 1) * m - 1) // (deficit * width)


def check_range(factors, m, s, p_bounds, q_max, n_upper, e_upper, counts):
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
            for p in range(low, high + 1):
                q, remainder = divmod(s * (p + 1) - e, deficit * p - s)
                if remainder == 0 and p < q <= q_max:
                    assert covered_by_fang(m * p * q, e)
        counts["small_excess_tests"] += 1


def check_two_fresh(factors, m, s, cutoff, counts):
    deficit = 2 * m - s
    # A repeated new prime for a primitive abundant completion satisfies S/D < p < S/D+1.
    p = s // deficit + 1
    excess = s * (p + 1) - deficit * p * p
    if p > cutoff and excess > 0 and not covered_by_fang(m * p * p, excess):
        margin, gap = profile(factors)
        total = s - m
        assert p * gap <= total - 2 * margin + 1
        assert excess <= (p + 1) * total - margin
        assert excess >= margin or excess not in small_holes(factors[:7], margin)
        counts["terminal_squares"] += 1

    lower_excluded = max(cutoff, s // deficit)
    low = lower_excluded + 1 + lower_excluded % 2
    high = (s + isqrt(s * (s + deficit) - 1)) // deficit
    if low > high:
        return
    # Exact empty-prime test for short windows, including the exceptional large prefix.
    if high - low <= 16 and next_prime(low - 1) > high:
        counts["empty_short_windows"] += 1
        return

    def upper(x):
        return m * s * x * (x + 1) // (deficit * x - s)

    q_max = (s * (low + 1) - 1) // (deficit * low - s)
    check_range(factors, m, s, (low, high), q_max,
                max(upper(low), upper(high)), s * (high + 1), counts)


def visit(factors, m, s, remaining, counts, omit_prime=None, two_level=False):
    assert s < 2 * m
    upper = None
    if factors:
        last = factors[-1]
        if s * (last + 1)**remaining <= 2 * m * last**remaining:
            return
        # Repeating the current largest prime precedes the coprime-cofactor tests.
        v, w = m * last, adjoin(factors, s, last)
        if remaining > 1 and w < 2 * v:
            visit(factors + (last,), v, w, remaining - 1, counts, omit_prime, two_level)
        elif remaining == 1 and w > 2 * v and not covered_by_fang(v, w - 2 * v):
            full = factors + (last,)
            margin, _ = profile(full)
            excess = w - 2 * v
            assert excess <= w - v - margin
            assert excess >= margin or excess not in small_holes(factors[:7], margin)
            counts["terminal_repetitions"] += 1

        cutoff = covered_fresh_primes(factors, m, s, remaining, counts)
        if cutoff is None:
            return
        if remaining == 1:
            deficit = 2 * m - s
            q_max = (s - 1) // deficit
            if q_max > cutoff:
                check_range(factors, m, s, None, q_max, m * q_max,
                            s - deficit * (cutoff + 1), counts)
            return
        if remaining == 2:
            check_two_fresh(factors, m, s, cutoff, counts)
            return
        # The new prefix mp must be deficient while another factor remains.
        cutoff = max(cutoff, s // (2 * m - s))
        if s * (cutoff + 2)**remaining <= 2 * m * (cutoff + 1)**remaining:
            return
        if two_level:
            upper = max_first_exception(factors, m, s, remaining)
            if upper is not None:
                counts["two_level_bounds"] += 1
                if upper <= cutoff:
                    return
        p = next_prime(cutoff)
    else:
        p = 3

    while (upper is None or p <= upper) and s * (p + 1)**remaining > 2 * m * p**remaining:
        v, w = m * p, s * (p + 1)
        if p != omit_prime and w < 2 * v:
            visit(factors + (p,), v, w, remaining - 1, counts, omit_prime, two_level)
        p = next_prime(p)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--factors", type=int, choices=range(3, 11), help="check a single factor count")
    parser.add_argument("--omit-prime", type=int, help="exclude prefixes containing this prime")
    parser.add_argument("--two-level", action="store_true", help="use the second-block deficit bound")
    args = parser.parse_args()
    assert 4**2 < 2 * 3**2
    for count in ([args.factors] if args.factors else range(3, 10)):
        results = Counter()
        visit((), 1, 1, count, results, args.omit_prime, args.two_level)
        print(count, dict(sorted(results.items())), flush=True)
