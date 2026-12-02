"""Exclude repetitions among the six prime factors after 1155, by ordered multiplicity."""

from collections import Counter
from functools import lru_cache, partial
from math import gcd, isqrt, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_nine_blocks import fang, nextprime, profile, terminal_check
from check_ten_repeated import eligible_excess, profile_limits


def compositions(n):
    if n == 0:
        yield ()
        return
    for a in range(1, n + 1):
        for rest in compositions(n - a):
            yield (a,) + rest


@lru_cache(65536)
def upper_multiplier(exponents, p):
    """Numerator and denominator of the abundancy bound with all primes at least p."""
    return (prod(sum(p**i for i in range(a + 1)) for a in exponents),
            p**sum(exponents))


def possible(m, sigma, exponents, p):
    numerator, denominator = upper_multiplier(exponents, p)
    return sigma * numerator > 2 * m * denominator


def remaining_ranges(m, sigma, count, low, high, limits):
    """Remove the interleaving interval for this count of distinct remaining primes."""
    if limits is None or limits[3] <= 0:
        return [(low, high)]
    cap = limits[3]
    common = gcd(sigma, 2 * m)
    if common * cap >= 2 * (count - 1) * m:
        first = low
    elif common * cap >= 2 * (count - 2) * m:
        deficit = 2 * m - sigma
        required = (2 * (count - 1) * m + cap - 1) // cap
        first = (sigma + max(deficit, required) + deficit - 1) // deficit
    else:
        return [(low, high)]

    first, last = max(first, low), min(cap, high)
    if first > last:
        return [(low, high)]
    return [(v, w) for v, w in ((low, first - 1), (last + 1, high)) if v <= w]


def final_power(blocks, m, sigma, exponent, stats, eligible, terminal, divisor_profile=profile):
    deficit = 2 * m - sigma
    last = blocks[-1][0]
    if exponent == 1:
        q = nextprime(last)
        high = (sigma - 1) // deficit
        if q <= high:
            terminal(blocks, m, sigma, None, None, high, m * high,
                     sigma - deficit * q, stats)
        return

    # mp must be deficient, and sigma(p^a)/p^a < p/(p-1).
    p = sigma // deficit + 1
    if p <= last or nextprime(p - 1) != p:
        return
    n = m * p**exponent
    total_sigma = sigma * sum(p**i for i in range(exponent + 1))
    excess = total_sigma - 2 * n
    if not eligible(excess) or fang(n, excess):
        return
    result = divisor_profile(blocks)
    if result is not None:
        margin, gap, _ = result
        total = sigma - m
        if p * gap <= total - 2 * margin + 1 and margin <= excess <= (p + 1) * total - margin:
            stats["scaled final powers"] += 1
            return
    margin, _, hits = divisor_profile(blocks + ((p, exponent),))
    assert margin < n and excess <= total_sigma - n - margin
    assert excess >= margin or (hits >> excess) & 1
    stats["full final powers"] += 1


def final_pair(blocks, m, sigma, low, high, stats, terminal):
    deficit = 2 * m - sigma
    if high - low < 3000:
        low = nextprime(low - 1)
    if low > high:
        return
    q_max = (sigma * (low + 1) - 1) // (deficit * low - sigma)
    if nextprime(low) > q_max:
        return
    n_max = max(m * sigma * x * (x + 1) // (deficit * x - sigma) for x in (low, high))
    terminal(blocks, m, sigma, low, high, q_max, n_max, sigma * (high + 1), stats)


def ten_factor_profile(blocks, m, sigma, remaining):
    return profile_limits(blocks, m, sigma)


def visit(blocks, m, sigma, exponents, stats, *, profile_for=ten_factor_profile, divisor_profile=profile,
          eligible=eligible_excess, terminal=partial(terminal_check, eligible_excess=eligible_excess)):
    """Enumerate complete prime powers with the given exponents in increasing prime order."""
    deficit = 2 * m - sigma
    assert deficit > 0
    count = len(exponents)
    if count == 1:
        final_power(blocks, m, sigma, exponents[0], stats, eligible, terminal, divisor_profile)
        return

    low = max(blocks[-1][0] + 1, sigma // deficit + 1)
    high = (2 * count * m - 1) // deficit
    if exponents == (1, 1):
        high = min(high, (sigma + isqrt(sigma * (sigma + deficit) - 1)) // deficit)
    if low > high or not possible(m, sigma, exponents, low):
        return

    limits = profile_for(blocks, m, sigma, sum(exponents))
    for first, last in remaining_ranges(m, sigma, count, low, high, limits):
        if exponents == (1, 1):
            final_pair(blocks, m, sigma, first, last, stats, terminal)
            continue
        a = exponents[0]
        p = nextprime(first - 1)
        while p <= last and possible(m, sigma, exponents, p):
            n = m * p**a
            new_sigma = sigma * sum(p**i for i in range(a + 1))
            if new_sigma < 2 * n:
                visit(blocks + ((p, a),), n, new_sigma, exponents[1:], stats,
                      profile_for=profile_for, divisor_profile=divisor_profile, eligible=eligible, terminal=terminal)
            p = nextprime(p)


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    seed = ((3, 1), (5, 1), (7, 1), (11, 1))
    patterns = [pattern for pattern in compositions(6) if max(pattern) > 1]
    assert len(patterns) == len(set(patterns)) == 31
    total = Counter()
    for pattern in patterns:
        counts = Counter()
        visit(seed, 1155, 2304, pattern, counts)
        total.update(counts)
        print(pattern, dict(counts), flush=True)
    print("Verified", len(patterns), "ordered multiplicity patterns", dict(total), flush=True)


if __name__ == "__main__":
    verify()
