"""Reduce a squarefree ten-factor odd weird number to a single six-prime prefix."""

from collections import Counter
from math import gcd, isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_ten_repeated import (eligible_excess, exceptions, fang, integer_pairs,
                                nextprime, primes_between, profile)

CORE = ((3, 1), (5, 1), (7, 1), (11, 1))
RETAINED = CORE + ((547, 1), (1291, 1))


def below_fang_size(m, sigma, last, remaining):
    """Upper-bound n by moving all surplus in the tail into its last factor."""
    k = j = 1
    for _ in range(remaining - 1):
        last = nextprime(last)
        k *= last
        j *= last + 1
    denominator = 2 * m * k - sigma * j
    return denominator > 0 and m * sigma * j * k < 10**28 * denominator


def limits(blocks, m, sigma, remaining, stats, eligible=eligible_excess):
    result = profile(blocks)
    if result is None:
        return None
    margin, gap, hits = result
    common = gcd(sigma, 2 * m)
    if any(eligible(e) and not (hits >> e) & 1 for e in range(common, margin, common)):
        if margin > 10**14 or not below_fang_size(m, sigma, blocks[-1][0], remaining):
            return None
        stats['profiles using Fang for holes'] += 1
    width = sigma - m - 2 * margin + 1
    cap = min(width, (m + width) // gap) if (gap + 1) * width >= gap * m else 0
    return margin, gap, width, cap


def terminal_pair(blocks, m, sigma, lower, stats, eligible=eligible_excess):
    """Certify every distinct final prime pair in a deficient-prefix range."""
    deficit = 2 * m - sigma
    low = max(lower, sigma // deficit) + 1
    high = (sigma + isqrt(sigma * (sigma + deficit) - 1)) // deficit
    if low > high:
        return
    if high - low < 3000:
        low = nextprime(low - 1)
    if low > high:
        return
    q_max = (sigma * (low + 1) - 1) // (deficit * low - sigma)
    if high - low < 50 and nextprime(low) > q_max:
        return
    n_max = max(m * sigma * x * (x + 1) // (deficit * x - sigma) for x in (low, high))
    e_max = sigma * (high + 1)
    if fang(n_max, e_max):
        return
    margin, gap, hits = profile(blocks)
    width = sigma - m
    assert gap * high <= width - 2 * margin + 1
    width *= low + 1
    assert gap * q_max <= width - 2 * margin + 1
    assert e_max <= (low + 2) * width - margin
    stats['terminal pair intervals'] += 1
    if n_max < 10**28:
        assert margin <= 10**14
        return
    common = gcd(sigma, 2 * m)
    for e in range(common, margin, common):
        if eligible(e) and not (hits >> e) & 1:
            for p, q in integer_pairs(sigma, deficit, low, high, e):
                assert q > q_max or fang(m * p * q, e), (blocks, p, q, e)
            stats['terminal excess equations'] += 1


def visit(blocks, m, sigma, remaining, retained, stats, *, eligible=eligible_excess, retain_ten_factor_prefix=True):
    assert remaining >= 2 and sigma < 2 * m
    if retain_ten_factor_prefix and blocks == RETAINED:
        assert (m, sigma, remaining) == (815634435, 1631268864, 4)
        retained.append(blocks)
        return
    last = blocks[-1][0]

    def possible(p):
        return sigma * (p + 1)**remaining > 2 * m * p**remaining

    if not possible(last + 1):
        return
    common = gcd(sigma, 2 * m)
    lower = last
    cap = 0
    result = limits(blocks, m, sigma, remaining, stats, eligible)
    if result is not None:
        margin, gap, width, cap = result
        if (2 * remaining * m * gap <= common * width
                and (sigma - m - margin) * (last + 1) >= sigma):
            stats['packed prefixes'] += 1
            return
        if cap > 0 and cap * common >= 2 * (remaining - 1) * m:
            lower = max(lower, cap)
            stats['interleaved prefixes'] += 1
    if not possible(lower + 1):
        return
    if remaining == 2:
        terminal_pair(blocks, m, sigma, lower, stats, eligible)
        return

    deficit = 2 * m - sigma
    lower = max(lower, sigma // deficit)
    lo, hi = lower + 1, (2 * remaining * m - 1) // deficit
    while lo <= hi:
        mid = (lo + hi) // 2
        if possible(mid):
            lo = mid + 1
        else:
            hi = mid - 1
    upper = hi
    if upper <= lower:
        return
    if cap > lower and cap * common >= 2 * (remaining - 3) * m:
        keep = exceptions(m, sigma, cap, remaining, lower, min(cap, upper), stats)
        primes = sorted(keep.union(primes_between(cap, upper)))
    else:
        primes = primes_between(lower, upper)
    for p in primes:
        visit(blocks + ((p, 1),), m * p, sigma * (p + 1), remaining - 1, retained, stats,
              eligible=eligible, retain_ten_factor_prefix=retain_ten_factor_prefix)


def first_prime_after_retained(stats):
    m, sigma, remaining = 815634435, 1631268864, 4
    deficit, common = 2 * m - sigma, gcd(2 * m, sigma)
    assert deficit == common == 6
    assert limits(RETAINED, m, sigma, remaining, stats) == (3, 2, m - 11, m - 11)
    cap = m - 11
    assert common * cap >= 2 * (remaining - 2) * m
    threshold = (2 * (remaining - 1) * m + cap - 1) // cap
    assert threshold == 7
    exceptional = (sigma + 6) // deficit
    assert deficit * exceptional - sigma == 6 and exceptional % 5 == 0
    assert not exceptions(m, sigma, cap, remaining, sigma // deficit, cap, stats)
    first = nextprime(cap)
    assert first == m - 4
    return first


def verify():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    assert nextprime(2304 // (2310 - 2304)) == 389
    beyond = nextprime(2297)
    assert 2304 * (beyond + 1)**6 <= 2310 * beyond**6
    retained = []
    stats = Counter()
    for p in primes_between(388, 2297):
        stats['first primes'] += 1
        visit(CORE + ((p, 1),), 1155 * p, 2304 * (p + 1), 5, retained, stats)
    assert retained == [RETAINED] and stats['first primes'] == 266
    first = first_prime_after_retained(stats)
    print(dict(sorted(stats.items())))
    print('Retained prime prefix', tuple(p for p, _ in retained[0]))
    print('Least possible first new prime', first)


if __name__ == '__main__':
    verify()
