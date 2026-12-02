"""Show that only excess 10 can survive the eight-factor prefix in fifteen-prefixes.md."""
from collections import Counter
from itertools import combinations
from math import gcd, isqrt, prod

from check_factor_bound import integer_pairs, next_prime, profile, small_holes
from check_fifteen_25 import divisor_sum
from check_fifteen_25_suffix import power_sum


def patterns(length):
    """All ways to group the sorted factor positions into prime powers."""
    if length == 0:
        yield ()
        return
    for groups in range(1, length + 1):
        for cuts in combinations(range(1, length), groups - 1):
            yield tuple(right - left
                        for left, right in zip((0,) + cuts, cuts + (length,)))


def exclude_small_deficit(m, s, last, exponents, h, remaining, counts):
    """Exclude deficit h after the given powers within a primitive abundant completion."""
    deficit = 2 * m - s
    if deficit <= 0 or h % gcd(2 * m, s):
        return
    if not exponents:
        assert deficit != h
        return
    low = max(last, s // deficit) + 1
    if exponents == (1, 1):
        # (Dp-S)(Dq-S) = S(S+D)+Dh and p<q bound the smaller factor.
        high = (s + isqrt(s * (s + deficit) + deficit * h - 1)) // deficit
        if low <= high:
            assert not any(integer_pairs(s, deficit, low, high, -h))
            counts['signed_pair_ranges'] += 1
        return
    exponent = exponents[0]
    if len(exponents) == 1:
        if exponent == 1:
            q, rest = divmod(s + h, deficit)
            assert rest or q <= last
        else:
            # D q^a = S(1+...+q^(a-1)) + h, so D(q-1) < S+h.
            for q in range(low, (s + h) // deficit + 2):
                assert 2 * m * q ** exponent - s * power_sum(q, exponent) != h
        counts['terminal_powers'] += 1
        return

    # The intermediate target u has sigma(u)/u = 2-h/u >= 2-h/m.
    # The final fifteen-factor integer must also be abundant.
    positions = sum(exponents)
    p = next_prime(low - 1)
    while (s * (p + 1) ** positions >= (2 * m - h) * p ** positions and
           s * (p + 1) ** remaining > 2 * m * p ** remaining):
        exclude_small_deficit(m * p ** exponent, s * power_sum(p, exponent),
                              p, exponents[1:], h, remaining - exponent, counts)
        p = next_prime(p)


def verify():
    core = (5, 7, 11, 13, 13, 17, 19)
    x = 23
    m, s = prod(core), divisor_sum(core)
    margin, gap = profile(core)
    common = gcd(2 * m, s)
    assert (m, s, margin, gap, common) == (21015995, 37946880, 16, 4, 10)
    assert [e for e in small_holes(core, margin) if e % common == 0] == [10]
    total = s - m
    width = total - 2 * margin + 1
    assert (total - margin) * (core[-1] + 1) >= s and x * gap <= width
    positions = 15 - len(core) - 1
    counts = Counter()
    for taken in range(positions):
        remaining = positions - taken
        largest_deficit = (2 * remaining * m * gap - 1) // width
        for h in range(common, largest_deficit + 1, common):
            for extra_x in range(taken + 1):
                exponent = 1 + extra_x
                for exponents in patterns(taken - extra_x):
                    exclude_small_deficit(m * x ** exponent, s * power_sum(x, exponent),
                                          x, exponents, h, positions - extra_x, counts)
    return counts


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    print(dict(verify()))
