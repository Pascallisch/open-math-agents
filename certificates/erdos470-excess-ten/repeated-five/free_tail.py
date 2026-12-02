"""Bound each support's power of five before using the terminal pair sum."""

from bisect import bisect_left
from collections import Counter
from math import gcd, isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "erdos470-coprime-to-six"))
from check_factor_bound import integer_pairs


def make_primes(limit):
    flags = bytearray([1]) * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p*p::p] = bytes((limit - p*p) // p + 1)
    return [p for p in range(7, limit, 2) if flags[p]]


PRIMES = make_primes(2_000_000)


def candidates(m, s, last, remaining, num, den, low):
    start = bisect_left(PRIMES, max(last + 1, low))
    for i in range(start, len(PRIMES)):
        p = PRIMES[i]
        if num * (p + 1)**remaining <= den * p**remaining:
            return
        if gcd(m * p, s * (p + 1)) == 1 and s * (p + 1) % 25:
            yield p
    raise ArithmeticError("prime table too small for complete search")


def fixed_power(x, m, s, last, remaining, counts):
    counts["fixed", remaining] += 1
    a, b = (5 * x - 1) * s, 8 * x * m
    assert a < b and remaining >= 2
    if 40 % gcd(a, b):
        return
    if remaining == 2:
        sig, d = a // 4, (b - a) // 4
        assert sig * 4 == a and d * 4 == b - a
        value = sig * (sig + d) - 10 * d
        if value <= 0:
            return
        low = max(last + 1, sig // d + 1)
        high = (sig + isqrt(value - 1)) // d
        if low <= high:
            counts["pair intervals"] += 1
            for p, q in integer_pairs(sig, d, low, high, 10):
                raise ArithmeticError(("integer final pair", x, m, p, q))
        return
    for p in candidates(m, s, last, remaining, a, b, a // (b - a) + 1):
        fixed_power(x, m * p, s * (p + 1), p, remaining - 1, counts)


def search(m, s, last, remaining, counts):
    counts["free", remaining] += 1
    d = 8 * m - 5 * s
    assert d != 0 and remaining >= 2
    if d > 0 and remaining > 2:
        for p in candidates(m, s, last, remaining, 5 * s, 8 * m, last + 1):
            search(m * p, s * (p + 1), p, remaining - 1, counts)
        return
    if d < 0:
        limit = (s - 1) // (-d)
    else:
        pmax = (5 * s + isqrt(25 * s * s + 5 * s * d)) // d
        if pmax <= last:
            return
        h = s * (pmax + 1)
        limit = h * (5 * h + 1) + 40
    x = 25
    while x <= limit:
        if gcd(m, (5 * x - 1) // 4) == 1:
            fixed_power(x, m, s, last, remaining, counts)
        x *= 5


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    for width in map(int, sys.argv[1:]):
        if width < 2:
            raise ValueError("at least two cofactor primes are required")
        counts = Counter()
        search(1, 1, 5, width, counts)
        print(width, sorted((str(k), v) for k, v in counts.items()), flush=True)
