"""Height-free support generation followed by the exact R374 height inverse."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, prod


def block(p, e):
    return (p ** (e + 1) - 1) // (p - 1)


def ceiling_fraction(f):
    return -(-f.numerator // f.denominator)


def prime_table(bound):
    flags = bytearray([1]) * (bound + 1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(bound) + 1):
        if flags[p]:
            flags[p * p::p] = bytes((bound - p * p) // p + 1)
    return flags


def recover(a, b, shift, minimums, fixed, counts, original=True):
    """Use decreasing saturation errors, with the least attaining power at each base."""
    min_n = prod(p**m for p, m in (minimums | fixed).items())
    upper = Fraction(a, b)
    for p, m in fixed.items():
        upper *= Fraction(block(p, m), p**m)
    for p, m in minimums.items():
        upper *= Fraction(p, p - 1)
        assert shift * p ** (m + 1) <= b * min_n
    assert len(minimums) + 1 < min(minimums)
    out = []

    def recurse(upper, rest, selected, previous):
        counts["height nodes"] += 1
        if not rest:
            n = prod(p**e for p, e in selected.items())
            s = prod(block(p, e) for p, e in selected.items())
            counts["literal leaves"] += 1
            if a * s == b * n + shift:
                out.append((n, dict(selected)))
            return
        if upper <= 1:
            return
        gap = upper.numerator - upper.denominator
        lower = max(previous + 1, -(-upper.numerator // gap))
        high = ((len(rest) + 1) * upper.numerator) // gap
        for p, m in rest.items():
            e = m
            power = p ** (e + 1)
            while power < lower:
                power *= p
                e += 1
            if power > high:
                continue
            if original and gcd(block(p, e), 105 * 157) != 1:
                continue
            if original and p == 317 and (e % 2 or e % 3 == 2):
                continue
            new_rest = rest.copy()
            del new_rest[p]
            selected[p] = e
            recurse(upper * Fraction(power - 1, power), new_rest, selected, power)
            del selected[p]

    recurse(upper, minimums, fixed.copy(), 0)
    return out


def candidate_intervals(counts):
    menu = (1049, 1163, 1181, 1193, 1277, 1319)
    first_flags = prime_table(10000)
    intervals = []
    for size in range(len(menu) + 1):
        for selected in combinations(menu, size):
            for fixed_1171 in (True, False):
                counts["prefix height classes"] += 1
                minimums = {317: 4, **dict.fromkeys(selected, 2)}
                fixed = {}
                if fixed_1171:
                    fixed[1171] = 1
                else:
                    minimums[1171] = 3
                lower_ratio = upper_ratio = Fraction(104, 105)
                for p, m in minimums.items():
                    lower_ratio *= Fraction(block(p, m), p**m)
                    upper_ratio *= Fraction(p, p - 1)
                for p, m in fixed.items():
                    index = Fraction(block(p, m), p**m)
                    lower_ratio *= index
                    upper_ratio *= index
                assert upper_ratio < 1
                first_bound = ceiling_fraction(2 / (1 - upper_ratio)) - 1
                assert first_bound < len(first_flags)
                for p in range(943, first_bound + 1):
                    if not first_flags[p] or p in minimums or p in fixed:
                        continue
                    p_limit = Fraction(p, p - 1)
                    if upper_ratio * p_limit**2 <= 1:
                        continue
                    down = lower_ratio * Fraction(block(p, 2), p * p)
                    up = upper_ratio * p_limit
                    if down >= 1:
                        counts["already nondeficient"] += 1
                        continue
                    assert up < 1, "an interval crossing requires its own refinement"
                    lo = max(p + 1, int(1 / (1 - down)))
                    hi = ceiling_fraction(1 / (1 - up)) - 1
                    if hi >= lo:
                        intervals.append((minimums, fixed, p, lo, hi))
    return intervals


if __name__ == "__main__":
    for min_heights, heights, fixed in [
        ({11: 2, 13: 2, 17: 2}, {11: 3, 13: 4, 17: 2}, {}),
        ({11: 2, 13: 2}, {11: 2, 13: 4}, {19: 1}),
    ]:
        actual = heights | fixed
        n = prod(p**e for p, e in actual.items())
        s = prod(block(p, e) for p, e in actual.items())
        if gcd(s, n) != 1:
            # The true integral shift can absorb the common gcd.
            shift = gcd(s, n)
        else:
            shift = 1
        a = pow(s // shift, -1, n // shift) + n
        b = (a * s - shift) // n
        test = recover(a, b, shift, min_heights, fixed, Counter(), original=False)
        assert (n, actual) in test
        print("actual-height control", actual, "recovered", len(test))
    counts = Counter()
    intervals = candidate_intervals(counts)
    max_q = max(hi for _, _, _, _, hi in intervals)
    flags = prime_table(max_q)
    assert flags[1171] and not block(1171, 2) % 3
    hits = []
    for minimums, fixed, p, lo, hi in intervals:
        counts["integer q positions"] += hi - lo + 1
        for q in range(lo, hi + 1):
            if not flags[q] or q in minimums or q in fixed:
                continue
            counts["ordered support occurrences"] += 1
            heights = minimums | {p: 2, q: 2}
            hits.extend(recover(104, 105, 157, heights, fixed, counts))
    print("largest certified q ceiling", max_q)
    print(dict(counts), "exact E942 hits", hits)
