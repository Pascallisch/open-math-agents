"""Exclude 0 < sigma(n)-2n <= 3450 for ten-factor odd weird numbers.

Uses the team's verified requirement that 1155 divides n and Fang's theorem.
Run with Python 3.9 or later and assertions enabled.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement
from math import gcd, isqrt, prod

BASE = (3, 5, 7, 11)
LIMIT = 3450
FANG_LIMIT = 10**28


def sigma(factors):
    return prod(sum(p**i for i in range(a + 1)) for p, a in Counter(factors).items())


def divisors(factors):
    values = [1]
    for p, a in Counter(factors).items():
        values = [d * p**i for d in values for i in range(a + 1)]
    return sorted(values)


def bits(factors):
    mask = (1 << (LIMIT + 1)) - 1
    reachable = 1
    for d in divisors(factors):
        if d > LIMIT:
            break
        reachable = (reachable | (reachable << d)) & mask
    return reachable


def primes(low, high):
    return [
        p
        for p in range(low | 1, high + 1, 2)
        if all(p % d for d in range(3, isqrt(p) + 1, 2))
    ]


def terminal(factors, m, s, e, lower, stats):
    d = 2 * m - s
    assert d > 0
    last = factors[-1]
    if last >= lower:
        # Repeat the largest prime once and choose the final prime.
        v = m * last
        w = sigma(factors + (last,))
        if w < 2 * v:
            q, rem = divmod(w - e, 2 * v - w)
            assert rem or q <= last or v * q < FANG_LIMIT
            assert (
                sigma(factors + (last, last)) - 2 * v * last != e
                or v * last < FANG_LIMIT
            )

    # One new prime repeated twice. Deficiency at mp and abundance at mp²
    # force S/D < p < S/D+1.
    p = s // d + 1
    assert p <= last or s * (p + 1) - d * p * p != e or m * p * p < FANG_LIMIT

    # Two distinct new primes. The n bound is convex on p>S/D.
    if e % gcd(s, d):
        return
    low = max(last + 1, s // d + 1)
    high = (s + isqrt(s * (s + d) - 1)) // d
    if high < low:
        return
    bound = max(m * s * x * (x + 1) // (d * x - s) for x in (low, high))
    if bound < FANG_LIMIT:
        return
    stats["terminal ranges"] += 1
    assert s * (s + d) > d * e
    for p in range(low, high + 1):
        num = s * (p + 1) - e
        den = d * p - s
        q, rem = divmod(num, den)
        # In the range q>p, the rational pq decreases with p.
        if q <= p or m * p * num < FANG_LIMIT * den:
            break
        stats["divisions"] += 1
        assert rem, (factors, e, p, q)


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    seed = prod(BASE)
    seed_sigma = sigma(BASE)
    assert (seed, seed_sigma) == (1155, 2304)
    assert all(sigma(BASE + (p,)) > 2 * seed * p for p in BASE)
    # For a 6-factor completion the first prime p satisfies this decreasing bound.
    ps = primes(389, LIMIT)
    first_high = max(p for p in ps if seed_sigma * (p + 1) ** 6 > 2 * seed * p**6)
    assert first_high == 2297 and seed_sigma * (LIMIT + 1) ** 6 <= 2 * seed * LIMIT**6
    small_sums = {p: bits(BASE + (p,)) for p in ps}
    seed_sums = bits(BASE)
    stats = Counter()
    for e in range(6, LIMIT + 1, 12):
        if gcd(e // 6, 6) != 1 or (seed_sums >> e) & 1:
            continue
        assert e >= first_high
        small = [p for p in ps if p <= e and not ((small_sums[p] >> e) & 1)]
        lower = e + 1
        for k in range(1, 7):
            for pattern in combinations_with_replacement(small, k):
                if pattern[0] > first_high:
                    continue
                factors = BASE + pattern
                m, s = prod(factors), sigma(factors)
                if e % gcd(s, 2 * m):
                    continue
                if s >= 2 * m:
                    assert k != 6 or s - 2 * m != e or m < FANG_LIMIT
                    continue
                left = 6 - k
                if s * (lower + 1) ** left <= 2 * m * lower**left:
                    continue
                bounds = []
                for j in range(left):
                    alpha = Fraction(s, m) * Fraction(lower + 1, lower) ** j
                    if alpha >= 2:
                        break
                    bounds.append(int(2 * (left - j) / (2 - alpha)))
                if len(bounds) == left and m * prod(bounds) < FANG_LIMIT:
                    continue
                stats["hard patterns"] += 1
                assert left in (2, 4)
                if left == 2:
                    terminal(factors, m, s, e, lower, stats)
                else:
                    candidates = primes(lower, bounds[1])
                    for i, p in enumerate(candidates):
                        if p > bounds[0]:
                            break
                        for q in candidates[i:]:
                            full = factors + (p, q)
                            v, w = prod(full), sigma(full)
                            if w < 2 * v:
                                terminal(full, v, w, e, lower, stats)
    print(dict(stats))


if __name__ == "__main__":
    verify()
