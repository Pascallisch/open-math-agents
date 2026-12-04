#!/usr/bin/env python3
"""Enumerate all odd primitive abundant numbers with at most k distinct primes.

All boundary comparisons use rational arithmetic. See report for coverage proof.
"""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from bisect import bisect_right
from itertools import accumulate, count
import json
from math import isqrt, prod
from pathlib import Path


@lru_cache(None)
def ratio(p, e):
    if e is None:
        return Fraction(p, p - 1)
    return Fraction(p**(e + 1) - 1, (p - 1) * p**e)


def product_ratio(primes, exponents):
    return prod((ratio(p, e) for p, e in zip(primes, exponents)), start=Fraction(1))


def deficient_regions(primes, bounds):
    """Yield (is_deficient, bounds, extremal_ratio) on a disjoint partition."""
    pending = [bounds]
    while pending:
        box = pending.pop()
        lower = tuple(lo for lo, hi in box)
        upper = tuple(hi for lo, hi in box)
        lower_ratio = product_ratio(primes, lower)
        if lower_ratio >= 2:
            yield False, box, lower_ratio
            continue
        upper_ratio = product_ratio(primes, upper)
        if upper_ratio <= 2:
            yield True, box, upper_ratio
            continue
        free = (i for i, (lo, hi) in enumerate(box) if hi is None)
        i = min(free, key=lambda i: primes[i]**(lower[i] + 1))
        prefix, suffix = box[:i], box[i + 1:]
        pending.append(prefix + ((lower[i] + 1, None),) + suffix)
        pending.append(prefix + ((lower[i], lower[i]),) + suffix)


def odd_primes_after(previous):
    for p in count(previous + 2 if previous > 2 else 3, 2):
        if all(p % d for d in range(3, isqrt(p) + 1, 2)):
            yield p


def primitivity(primes, exponents, ratio_n):
    for p, e in zip(primes, exponents):
        if ratio_n * ratio(p, e - 1) >= 2 * ratio(p, e):
            return False
    return True


def all_divisors(primes, exponents):
    divisors = [1]
    for p, e in zip(primes, exponents):
        divisors = [d * p**a for d in divisors for a in range(e + 1)]
    return sorted(divisors)


def witness(primes, exponents, excess):
    divisors = all_divisors(primes, exponents)[:-1]
    prefix_sums = [0, *accumulate(divisors)]

    @lru_cache(None)
    def search(count, target):
        if target == 0:
            return ()
        count = bisect_right(divisors, target, 0, count)
        if count == 0 or prefix_sums[count] < target:
            return None
        d = divisors[count - 1]
        rest = search(count - 1, target - d)
        if rest is not None:
            return rest + (d,)
        return search(count - 1, target)

    return search(len(divisors), excess)


def main():
    ap = ArgumentParser()
    ap.add_argument("k", type=int)
    ap.add_argument("--output", type=Path)
    args = ap.parse_args()
    k = args.k
    stats = Counter()
    primitives = []

    def visit(primes, regions):
        cap = max(r for box, r in regions)
        depth = len(primes)
        remaining = k - depth
        stats[f"prefixes_depth_{depth}"] += 1
        if remaining == 0:
            return
        for q in odd_primes_after(primes[-1] if primes else 2):
            if cap * ratio(q, None)**remaining <= 2:
                break
            active = [(box, upper) for box, upper in regions
                      if upper * ratio(q, None)**remaining > 2]
            new_primes = primes + (q,)
            child_regions = []
            for box, upper in active:
                for deficient, child, extremum in deficient_regions(new_primes, box + ((1, None),)):
                    if deficient:
                        child_regions.append((child, extremum))
                    elif extremum > 2:
                        exponents = tuple(lo for lo, hi in child)
                        if primitivity(new_primes, exponents, extremum):
                            n = prod(p**e for p, e in zip(new_primes, exponents))
                            excess = n * (extremum - 2)
                            assert excess.denominator == 1
                            primitives.append((n, new_primes, exponents, excess.numerator))
            if child_regions and remaining > 1:
                visit(new_primes, child_regions)

    visit((), [((), Fraction(1))])
    assert len({n for n, _, _, _ in primitives}) == len(primitives)
    primitives.sort()
    rows = []
    for n, primes, exponents, excess in primitives:
        selected = witness(primes, exponents, excess)
        rows.append({"n": n, "primes": primes, "exponents": exponents,
                     "excess": excess, "excess_witness": selected})
    print(json.dumps({"k": k, "statistics": stats,
                      "by_distinct_primes": Counter(len(ps) for n, ps, es, x in primitives),
                      "total": len(primitives),
                      "excess_witnesses": sum(row["excess_witness"] is not None for row in rows),
                      "largest_n": max((n for n, ps, es, x in primitives), default=0),
                      "largest_excess": max((x for n, ps, es, x in primitives), default=0),
                      "largest_prime": max((ps[-1] for n, ps, es, x in primitives), default=0)}, indent=2))
    if args.output:
        with args.output.open("w") as output:
            for row in rows:
                output.write(json.dumps(row) + "\n")


if __name__ == "__main__":
    main()
