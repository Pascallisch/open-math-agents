"""Exact saturation and certified reciprocal-cube tests on the logarithm receipts."""

from collections import Counter
from functools import cache
from math import comb, isqrt, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
V, Y, X, K = 9018009, 18034354, 22022, 22021
SCALE = 10**50


def primes_between(lo, hi):
    flags = bytearray([1]) * (hi - lo + 1)
    basis = []
    for p in range(2, isqrt(hi) + 1):
        if any(p % q == 0 for q in basis if q*q <= p):
            continue
        basis.append(p)
        start = max(p*p, ((lo + p - 1) // p) * p) - lo
        flags[start::p] = bytes((hi - lo - start) // p + 1)
    return [lo + i for i, flag in enumerate(flags) if flag]


@cache
def cube(p):
    return SCALE // p**3


@cache
def first_obstruction(p):
    value = p*p + p + 1
    for ell in (3, 7, 13, 31):
        if value % ell == 0:
            return ell
    return 32


def ceiling(a, b):
    return -(-a // b)


def intervals(run, pair, rank, numerator, denominator, allowed):
    # A lower fixed-point estimate on a reciprocal cube has error <1.
    # All thresholds are rounded outwards, including the one-sided D errors.
    dlo = numerator * SCALE // denominator
    lo = dlo - ceiling(rank * SCALE, V**5)
    hi = dlo + 1 + ceiling((K * comb(rank, 2) + 1) * SCALE, K * V**6)
    rows = [cube(p) for p in run if allowed(p)]
    outside = [[cube(p)] if allowed(p) else [] for p in pair]
    big, small = [0], [0]
    for large, little in zip(rows, reversed(rows)):
        big.append(big[-1] + large)
        small.append(small[-1] + little)
    cases = []
    for i in range(1 + len(outside[0])):
        for j in range(1 + len(outside[1])):
            extra = i * cube(pair[0]) + j * cube(pair[1])
            for nr in range(len(big)):
                if small[nr] + extra <= hi and big[nr] + extra + nr + i + j >= lo:
                    cases.append((i, j, nr))
    return cases


def main():
    primes = primes_between(V+1, Y)
    prime_set = set(primes)
    assert len(primes) == 549830 and primes[:1] == [9018011]
    assert all(pow(X, (ell-1)//2, ell) != 1 for ell in (3, 7, 13, 31))
    totals = Counter()
    remaining = []
    supports = set()
    by_rank = Counter()
    stages = [
        ("all", lambda p: True),
        *[(f"through-{ell}", lambda p, bound=ell: first_obstruction(p) > bound)
          for ell in (3, 7, 13, 31)],
    ]
    with (HERE / "palette-run-two-near-log.tsv").open() as logfile, (
        HERE / "palette-run-two-near-cards.tsv"
    ).open("w") as cards:
        print("start_index run_length first last p q rank outcome cube_patterns",file=cards)
        for line in logfile:
            i, length, first, last, p, q = map(int, line.split())
            run = primes[i:i+length]
            rank = length + 2
            assert 410 <= rank <= 818 and (run[0], run[-1]) == (first, last)
            assert V < p < q <= Y and q - p <= 2000 and {p, q} <= prime_set
            assert p not in run and q not in run
            support = tuple(sorted([*run, p, q]))
            supports.add(support)
            rad = prod(support)
            den = K * rad
            num = den - X * prod(p-1 for p in support)
            outcome, cases = "saturation-fail", []
            mod3_cases = []
            if 0 < num * V**3 < rank * den:
                totals["saturation"] += 1
                by_rank[rank] += 1
                for name, allowed in stages:
                    cases = intervals(run, (p, q), rank, num, den, allowed)
                    if name == "through-3" and cases:
                        mod3_cases = cases
                    if not cases:
                        outcome = name + "-fail"
                        break
                    totals[name] += 1
                else:
                    outcome = "survives"
                    remaining.append((i, length, p, q, cases))
            if mod3_cases:
                print("mod-3 survivor", first, last, p, q, rank, mod3_cases, outcome)
            print(i, length, first, last, p, q, rank, outcome,
                  ",".join(f"{aa}/{bb}/{nn}" for aa, bb, nn in cases) or "-", file=cards)
    print("distinct logged supports", len(supports))
    print("rank-dependent saturation passes", totals["saturation"])
    print("rank range of saturation passes", min(by_rank), max(by_rank))
    for name, _ in stages:
        print("passes", name, totals[name])
    for card in remaining:
        print("potential", card)


if __name__ == "__main__":
    main()
