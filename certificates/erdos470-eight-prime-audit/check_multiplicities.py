"""Check the repeated-prime cases in the eight-factor odd weird number bound.

Run with Python 3.9 or newer and assertions enabled. See README.md for the
derivation, the two bounds taken from Fang (2022) and the squarefree case.
"""

from collections import Counter
from functools import lru_cache
from math import isqrt, prod

from check_maximum import following_prime


SMALL_N = 10**21
LARGER_N = 10**28
SMALL_EXCESS = 10**14


def append_prime(path, m, s, p):
    # If p^a exactly divides m, replace sigma(p^a) by sigma(p^(a+1)).
    geometric_sum = 1
    for t in reversed(path):
        if t != p:
            break
        geometric_sum = 1 + p * geometric_sum
    assert s % geometric_sum == 0
    return m * p, (s // geometric_sum) * (p * geometric_sum + 1)


def fang_covers(n_upper, excess_upper):
    assert n_upper < LARGER_N
    return n_upper < SMALL_N or excess_upper < SMALL_EXCESS


@lru_cache(None)
def seed_profile(seed):
    assert seed in (315, 1155)
    reachable = 1
    total = gap = 0
    for d in range(1, seed):
        if seed % d == 0:
            gap = max(gap, d - total)
            reachable |= reachable << d
            total += d
    missing = [i for i in range(total // 2 + 1) if not (reachable >> i) & 1]
    low = max(missing, default=-1) + 1
    assert 2 * low <= total
    assert all((reachable >> i) & 1 for i in range(low, total - low + 1))
    return total, gap, low


def certify_interval(path, p_low, p_high, q_upper, excess_upper, repeat):
    # The last two primes are p,q. The first six are fixed. At the two
    # distinct tail positions, lower bounds on totals suffice for all p,q.
    assert len(path) == 6
    seed = prod(path[:4])
    total, gap, low = seed_profile(seed)
    a, b = path[4:]
    assert path[3] < a < b
    for factor in (a, b):
        assert factor * gap <= total - 2 * low + 1
        total *= 1 + factor
    if repeat:
        assert p_low == p_high == b
        # Add b² times the list from just before the first b was appended.
        assert b * b * gap <= total - 2 * low + 1
        total += (total // (b + 1)) * b * b
    else:
        assert b < p_low <= p_high
        assert p_high * gap <= total - 2 * low + 1
        total *= p_low + 1
    assert q_upper * gap <= total - 2 * low + 1
    total *= p_low + 1  # q > p >= p_low
    assert low <= SMALL_EXCESS <= excess_upper <= total - low
    # E below SMALL_EXCESS is already covered by Fang.


def check_pair(path, m, s, counts):
    last = path[-1]
    deficit = 2 * m - s
    assert deficit > 0
    counts["prefixes"] += 1

    # The penultimate prime equals the previous factor.
    v, w = append_prime(path, m, s, last)
    if w < 2 * v:
        n, sn = append_prime(path + (last,), v, w, last)
        if sn > 2 * n:
            assert fang_covers(n, sn - 2 * n)
        d = 2 * v - w
        q_upper = (w - 1) // d
        if q_upper > last:
            e_upper = w - d * (last + 1)
            if not fang_covers(v * q_upper, e_upper):
                certify_interval(path, last, last, q_upper, e_upper, True)
                counts["repeated_penultimate_interval"] += 1

    # The two remaining primes are equal to each other and new to m.
    # Deficiency of mp gives Dp>S. Abundance of mp² requires (Dp-S)p<S,
    # so 0 < p-S/D < 1. Testing its only possible integer also covers primes.
    p = s // deficit + 1
    if p > last:
        excess = s * (p + 1) - deficit * p * p
        if excess > 0:
            assert fang_covers(m * p * p, excess)

    # Both remaining primes are new and distinct. To have a repetition,
    # the fixed prefix must already contain one.
    if len(set(path)) == len(path):
        return
    low = following_prime(max(last, s // deficit))
    high = (s + isqrt(s * (s + deficit) - 1)) // deficit
    if low > high:
        return

    def upper(x):
        return m * s * x * (x + 1) // (deficit * x - s)

    n_upper = max(upper(low), upper(high))
    e_upper = s * (high + 1)
    if not fang_covers(n_upper, e_upper):
        # S(p+1)/(Dp-S) decreases on p>S/D.
        q_upper = (s * (low + 1) - 1) // (deficit * low - s)
        certify_interval(path, low, high, q_upper, e_upper, False)
        counts["repeated_prefix_interval"] += 1


def visit(path, m, s, remaining, counts):
    assert s < 2 * m
    if remaining == 2:
        check_pair(path, m, s, counts)
        return
    p = path[-1] if path else 3
    # Each of r future factors contributes a multiplier at most 1+1/p
    # to sigma(n)/n, even if the factor already divides the prefix.
    while s * (p + 1)**remaining > 2 * m * p**remaining:
        next_m, next_s = append_prime(path, m, s, p)
        if next_s < 2 * next_m:
            visit(path + (p,), next_m, next_s, remaining - 1, counts)
        p = following_prime(p)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert (3 + 1)**2 < 2 * 3**2  # at most two odd prime factors
    for factors in range(3, 9):
        counts = Counter()
        visit((), 1, 1, factors, counts)
        print(f"Omega={factors}: {dict(counts)}")
