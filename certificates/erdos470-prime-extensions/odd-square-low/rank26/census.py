"""Enumerate admissible 25-prime prefixes by choosing the largest prime first."""

from array import array
from bisect import bisect_right
from collections import Counter
from math import isqrt, prod
from pathlib import Path
import json

here = Path(__file__).resolve().parent
CAP_FOR_PRIME_COUNTS = 12_461_463


def primes_up_to(n):
    odd = bytearray([1]) * ((n + 1) // 2)
    odd[0] = 0
    for p in range(3, isqrt(n) + 1, 2):
        if odd[p // 2]:
            start = p * p // 2
            odd[start::p] = bytes((len(odd) - 1 - start) // p + 1)
    return array("I", [2] + [2 * i + 1 for i in range(1, len(odd)) if odd[i]])


def enumerate_all():
    all_primes = primes_up_to(CAP_FOR_PRIME_COUNTS)
    allowed = [p for p in all_primes[:200] if p == 109 or p > 135]
    end = bisect_right(allowed, 1141)
    smallest = [prod(allowed[:i]) for i in range(25)]
    denominator = [prod(p - 1 for p in allowed[:i]) for i in range(25)]
    rank26 = [Counter() for _ in range(10)]
    totals = Counter()
    largest = 0
    maximum_prefix = None
    for pos in range(24, end):
        p = allowed[pos]
        q0 = allowed[pos + 1]
        base_count = bisect_right(all_primes, p)
        base = []

        def descend(k, upper, n, d, mask):
            nonlocal largest, maximum_prefix
            if k == 0:
                assert n * q0 > d * (q0 - 1)
                if n > d:
                    totals["crossing_prefixes"] += 1
                    return
                assert n < d
                cap = (d - 1) // (d - n)
                if cap > largest:
                    largest = cap
                    maximum_prefix = list(reversed(base)) + [p]
                if cap > CAP_FOR_PRIME_COUNTS:
                    raise ArithmeticError(("Enlarge the prime-count sieve", cap))
                count = bisect_right(all_primes, cap) - base_count
                assert count > 0
                totals["deficient_prefixes"] += 1
                totals["full_supports"] += count
                if mask == 511:
                    m = 9
                else:
                    missing = 511 ^ mask
                    m = (missing & -missing).bit_length() - 1
                entry = rank26[m]
                entry["prefixes"] += 1
                entry["supports"] += count
                entry["largest_cap"] = max(entry["largest_cap"], cap)
                return
            a = n * q0 * smallest[k - 1]
            b = d * (q0 - 1) * denominator[k - 1]
            for i in range(k - 1, upper):
                v = allowed[i]
                if a * v <= b * (v - 1):
                    break
                base.append(v)
                descend(
                    k - 1, i, n * v, d * (v - 1), mask | (1 << i) if i < 9 else mask
                )
                base.pop()

        descend(24, pos, 7 * p, 8 * (p - 1), 0)
    result = dict(
        totals=totals,
        max_cap=largest,
        extremal=maximum_prefix,
        by_first_omitted={
            str(allowed[i]) if i < 9 else "none": v for i, v in enumerate(rank26)
        },
    )
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required.")
    enumerate_all()
