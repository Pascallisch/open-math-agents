"""Check that an odd weird number with nine prime factors must have 5 and 7.

Run with Python 3.9 or newer, with assertions enabled. Factor counts include
multiplicity. This verifies every count through nine for each excluded prime.
The separate 3-free result rules out a third class of nine-factor candidates.
"""
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt


@lru_cache(None)
def next_prime(last, excluded):
    p = last + 2
    while p == excluded or any(p % i == 0 for i in range(3, isqrt(p) + 1, 2)):
        p += 2
    return p


def divisors(factors):
    values = [1]
    for p, exponent in Counter(factors).items():
        powers = [p**k for k in range(exponent + 1)]
        values = [d * power for d in values for power in powers]
    return sorted(values)


def append_sigma(factors, s, p):
    old = 1
    for t in reversed(factors):
        if t != p:
            break
        old = 1 + p * old
    assert s % old == 0
    return s // old * (p * old + 1)


def fang(size, excess):
    return size < 10**21 or (size < 10**28 and excess < 10**14)


def divisor_profile(ds):
    """Return the attained interval margin and the first segment's exact bitset."""
    total = gap = 0
    reachable = 1
    margin = None
    for d in ds[:-1]:
        gap = max(gap, d - total)
        if margin is None:
            reachable |= reachable << d
            if total + d > 600:
                mask = (1 << ((total + d)//2 + 1)) - 1
                low = max(1, (mask & ~reachable).bit_length())
                if total + d > 2*low + d:
                    margin = low
        else:
            assert d <= total - 2*margin + 1
        total += d
    assert margin is not None and margin <= 10**14
    return total, gap, margin, reachable


def check_small_pair(m, sigma, deficit, excess, low, high):
    """The inputs S,D,E are reduced by their common factor."""
    # (Dp-S)(Dq-S) = S(S+D)-DE. Since q>p and Dp>S,
    # only factors Dp-S smaller than the square root can occur.
    product = sigma * (sigma + deficit) - deficit * excess
    root = isqrt(product - 1)
    high = min(high, (root + sigma) // deficit)
    if high < low:
        return

    # Check a short initial segment directly, then solve by the sum p+q.
    width = max(1, isqrt(sigma**2 // deficit**3))
    cutoff = min(high + 1, low + width)
    for p in range(low, cutoff):
        q, remainder = divmod(sigma * (p + 1) - excess, deficit * p - sigma)
        assert remainder or q <= p or m * p * q < 10**28
    if cutoff > high:
        return

    # p+q = (2S + x + product/x)/D decreases up to x = sqrt(product).
    first = 2 * cutoff + 1
    last = cutoff + (sigma * (cutoff + 1) - excess) // (deficit * cutoff - sigma)
    residue = (excess * pow(sigma, -1, deficit) - 1) % deficit if deficit > 1 else 0
    for pair_sum in range(first + (residue - first) % deficit, last + 1, deficit):
        pair_product = (sigma * (pair_sum + 1) - excess) // deficit
        disc = pair_sum**2 - 4 * pair_product
        if disc <= 0:
            continue
        delta = isqrt(disc)
        if delta**2 == disc and (pair_sum - delta) % 2 == 0:
            p, q = (pair_sum - delta) // 2, (pair_sum + delta) // 2
            assert p < cutoff or p > high or m * p * q < 10**28


def certify_tail(factors, m, s, size, excess, p_range, q_max, counts):
    """Both the final prime q and the optional penultimate prime p are new."""
    if fang(size, excess):
        return
    ds = divisors(factors)
    assert ds[-1] == m and sum(ds) == s
    total, gap, margin, _ = divisor_profile(ds)
    if p_range is not None:
        low, high = p_range
        assert high * gap <= total - 2*margin + 1
        total *= low + 1
        q_low = low + 1
    else:
        q_low = factors[-1] + 1
    assert q_max * gap <= total - 2*margin + 1
    assert excess <= total * (q_low + 1) - margin
    counts["interval_ranges"] += 1

    if size < 10**28:
        assert margin <= 10**14
        return
    common = gcd(s, 2*m)
    small_sums = 1
    for d in ds:
        if d >= margin:
            break
        small_sums |= small_sums << d
    for e in range(common, margin, common):
        if (small_sums >> e) & 1:
            continue
        counts["individual_excess_checks"] += 1
        if p_range is None:
            q, remainder = divmod(s - e, 2*m - s)
            assert remainder or q <= factors[-1] or m*q < 10**28
        else:
            check_small_pair(m, s // common, (2*m - s) // common, e // common, low, high)
    counts["above_size_cutoff"] += 1


def final_two(factors, m, s, counts):
    last = factors[-1]
    d = 2*m - s
    # A repetition of the previous prime, followed by either the same
    # prime again or one new prime q.
    v, w = m * last, append_sigma(factors, s, last)
    if w < 2*v:
        longer = factors + (last,)
        n = v * last
        exact = append_sigma(longer, w, last) - 2*n
        if exact > 0:
            assert fang(n, exact)
        q_max = (w - 1) // (2*v - w)
        if q_max > last:
            certify_tail(longer, v, w, v*q_max, w - (2*v - w)*(last + 1),
                         None, q_max, counts)

    # A new prime p repeated twice must be the only integer in
    # (s/d,s/d+1), since mp is deficient and mp² abundant.
    p = s // d + 1
    e = s * (p + 1) - d * p**2
    if p > last and e > 0 and not fang(m*p*p, e):
        total, gap, margin, reachable = divisor_profile(divisors(factors))
        assert p * gap <= total - 2*margin + 1
        assert e <= (p + 1) * total - margin
        assert e >= margin or (reachable >> e) & 1
        counts["terminal_squares"] += 1

    # Two distinct new primes: mpq < ms*p*(p+1)/(dp-s), a convex
    # function of p on the allowed interval.
    lower_excluded = max(last, s // d)
    low = lower_excluded + 1 + lower_excluded % 2
    high = (s + isqrt(s*(s + d) - 1)) // d
    if low <= high:
        size = max(m*s*x*(x + 1) // (d*x - s) for x in (low, high))
        q_max = (s*(low + 1) - 1) // (d*low - s)
        certify_tail(factors, m, s, size, s*(high + 1), (low, high), q_max, counts)


def search(factors, m, s, remaining, excluded, counts):
    assert s < 2*m
    if remaining == 2:
        counts["prefixes"] += 1
        final_two(factors, m, s, counts)
        return
    p = factors[-1] if factors else 3
    while s*(p + 1)**remaining > 2*m*p**remaining:
        v, w = m*p, append_sigma(factors, s, p)
        if w < 2*v:
            search(factors + (p,), v, w, remaining - 1, excluded, counts)
        p = next_prime(p, excluded)


def verify(maximum, excluded):
    assert 4**2 < 2*3**2
    counts = Counter()
    for k in range(3, maximum + 1):
        search((), 1, 1, k, excluded, counts)
    print(maximum, excluded, dict(counts), flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ten", action="store_true", help="also extend the 5-free check through ten")
    args = parser.parse_args()
    verify(9, 5)
    verify(9, 7)
    if args.ten:
        verify(10, 5)
