#!/usr/bin/env python3
"""Verify divisor subset-sum coverage for a finite family of odd deficient cores."""

import argparse
from collections import Counter
from hashlib import sha256
from heapq import merge

from sympy import divisors, factorint, nextprime


MIN_PRODUCT = 10**28
MAX_SEED = 2_000_000
MAX_PREFIX_PRIME = 2**64 - 1
EXTRA_PRIMES = 5
BRANCHES = 3
COEFFICIENTS = (0, 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15)


def ceil_div(a, b):
    return -(-a // b)


def union(intervals):
    """Merge a sorted stream of closed integer intervals, including adjacent runs."""
    out = []
    for left, right in intervals:
        if not out or left > out[-1][1] + 1:
            out.append((left, right))
        elif right > out[-1][1]:
            out[-1] = (out[-1][0], right)
    return out


def intersect(first, second):
    out = []
    i = j = 0
    while i < len(first) and j < len(second):
        x, y = first[i]
        a, b = second[j]
        if max(x, a) <= min(y, b):
            out.append((max(x, a), min(y, b)))
        if y <= b:
            i += 1
        if b <= y:
            j += 1
    return out


def complement(intervals, upper):
    """Complement in the closed integer interval [0, upper]."""
    out = []
    start = 0
    for left, right in intervals:
        if start < left:
            out.append((start, left - 1))
        start = right + 1
    if start <= upper:
        out.append((start, upper))
    return out


def reachable(divisor_list, cap):
    runs = [(0, 0)]
    for value in sorted(divisor_list):
        if value > cap:
            break
        shifted = ((a + value, min(b + value, cap)) for a, b in runs if a + value <= cap)
        runs = union(merge(runs, shifted))
    return runs


def forbidden(divisor_list, cap):
    """Independent subset-sum recurrence, tracking excluded sums."""
    holes = []
    total = 0
    for value in sorted(divisor_list):
        if value > cap:
            break
        end = min(cap, total + value)
        without_value = holes + ([(total + 1, end)] if total < end else [])
        with_value = [(0, value - 1)]
        with_value.extend((a + value, min(b + value, end)) for a, b in holes if a + value <= end)
        holes = intersect(without_value, with_value)
        total = end
    if total < cap:
        holes.append((total + 1, cap))
    return holes


def uncovered(sigma, deficiency, lo, hi, divisor_list, method):
    """Count every odd last factor in the domain whose excess lacks a certificate."""
    cap = sigma - deficiency * lo
    if method == 'reachable':
        runs = reachable(divisor_list, cap)
        holes = complement(runs, cap)
    else:
        holes = forbidden(divisor_list, cap)
        runs = complement(holes, cap)

    # Write p = 2j+1, initially restricted only by lo <= p <= hi.
    outstanding = [(lo // 2, (hi - 1) // 2)] if lo // 2 <= (hi - 1) // 2 else []
    for c in COEFFICIENTS:
        if not any(a <= c <= b for a, b in runs):
            continue
        v = deficiency + c
        # A hole [a,b] excludes this certificate when a <= sigma-v*(2j+1) <= b.
        blocked = []
        for a, b in reversed(holes):
            lower = ceil_div(sigma - v - b, 2 * v)
            upper = (sigma - v - a) // (2 * v)
            if lower <= upper:
                blocked.append((lower, upper))
        # Negative remainders also fail. Remainders above cap are impossible on this domain.
        first_negative = (sigma - v) // (2 * v) + 1
        if first_negative <= (hi - 1) // 2:
            blocked.append((first_negative, (hi - 1) // 2))
        outstanding = intersect(outstanding, blocked)
        if not outstanding:
            break
    return outstanding, len(runs)


def seeds():
    sums = [1] * (MAX_SEED + 1)
    for d in range(3, MAX_SEED + 1, 2):
        for multiple in range(d, MAX_SEED + 1, 2 * d):
            sums[multiple] += d
    for m in range(3, MAX_SEED + 1, 2):
        sigma = sums[m]
        deficiency = 2 * m - sigma
        if not (0 < deficiency <= 5000 and sigma >= 125 * deficiency):
            continue
        largest = int(max(factorint(m)))
        if largest * deficiency < sigma:
            ds = tuple(map(int, divisors(m)))
            assert sum(ds) == sigma
            yield m, sigma, largest, ds


def cores(m, sigma, largest, ds, remaining, path):
    yield m, sigma, largest, ds, path
    if not remaining:
        return
    start = max(largest, sigma // (2 * m - sigma))
    for _ in range(BRANCHES):
        if start >= MAX_PREFIX_PRIME:
            break
        p = int(nextprime(start))
        if p > MAX_PREFIX_PRIME:
            break
        yield from cores(m * p, sigma * (p + 1), p, ds + tuple(d * p for d in ds),
                         remaining - 1, path + (p,))
        start = p


def check_examples(method):
    # The first two cases must survive. The second has a composite final factor.
    for m, factor, expect_uncovered in ((10, 7, True), (52, 15, True), (315, 67, False)):
        ds = tuple(map(int, divisors(m)))
        sigma = sum(ds)
        missed, _ = uncovered(sigma, 2 * m - sigma, factor, factor, ds, method)
        assert bool(missed) == expect_uncovered


def verify(method):
    check_examples(method)
    counts = Counter()
    seen = set()
    digest = sha256()
    largest_endpoint = 0
    largest_path = ()
    for seed, sigma, largest, ds in seeds():
        counts['seeds'] += 1
        for m, s, last, values, path in cores(seed, sigma, largest, ds, EXTRA_PRIMES, (seed,)):
            deficiency = 2 * m - s
            assert deficiency > 0
            lo = max(last + 1, ceil_div(MIN_PRODUCT, m))
            hi = (s - 1) // deficiency
            if lo > hi or m in seen:
                continue
            seen.add(m)
            counts['distinct cores with a nonempty integer interval'] += 1
            counts['odd factor/core pairs in domain'] += (hi + 1) // 2 - lo // 2
            missed, run_count = uncovered(s, deficiency, lo, hi, values, method)
            missed_count = sum(b - a + 1 for a, b in missed)
            counts['subset-sum intervals before projecting to final factors'] += run_count
            counts['uncovered odd factor/core pairs (including composites)'] += missed_count
            if missed:
                print('UNCOVERED', m, 'odd p=2j+1 for j in', missed)
            digest.update(f'{m} {s} {last} {lo} {hi} {missed_count}\n'.encode('ascii'))
            if m * hi > largest_endpoint:
                largest_endpoint, largest_path = m * hi, path
    print('method:', method)
    for name, value in counts.items():
        print(f'{name}: {value}')
    print('largest product endpoint (before primality):', largest_endpoint)
    print('seed and prefix primes at that endpoint:', *largest_path)
    print('ordered domain SHA-256:', digest.hexdigest())
    if counts['uncovered odd factor/core pairs (including composites)']:
        raise SystemExit(1)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--method', choices=('reachable', 'forbidden'), default='reachable')
    verify(parser.parse_args().method)
