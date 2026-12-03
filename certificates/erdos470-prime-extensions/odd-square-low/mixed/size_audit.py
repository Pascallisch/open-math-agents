"""Bound each gain independently by quadratic reciprocity and integer upward rounding."""

import json
from itertools import product
from math import gcd, isqrt
from pathlib import Path
import sys

POWER = 10107
PRICE = 1 << 45
SCALE = 1 << 192


def character(n):
    # (-30/n) = (2/n)(n/3)(n/5) on odd units modulo 120.
    assert gcd(n, 30) == 1
    two = 1 if n % 8 in (1, 7) else -1
    three = 1 if n % 3 == 1 else -1
    five = 1 if n % 5 in (1, 4) else -1
    return two * three * five


def prime_list(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = bytes(2)
    for i in range(2, isqrt(limit) + 1):
        if flags[i]:
            start = i * i
            flags[start::i] = bytes((limit - start) // i + 1)
    return [p for p in range(2, limit + 1) if flags[p]]


def ceil_ratio(a, b):
    return -((-a) // b)


def geometric_mod(p, e, q):
    return sum(pow(p, j, q) for j in range(e + 1)) % q


def check(report):
    primes = prime_list(99999)
    forbidden = [5, 7] + [r for r in primes if r > 7 and character(r) == -1]
    assert 2001**POWER <= 2001**2 * 2000**POWER
    active = {}
    for p in primes:
        if p > 2000:
            break
        if p != 109 and p <= 135:
            continue
        denominator, numerator = (p - 1) ** POWER, p**POWER
        assert p**72 * denominator >= numerator
        sigma = 1
        choices = {0: SCALE}
        for e in range(2, 72, 2):
            sigma = p * p * sigma + p + 1
            if any(sigma % r == 0 for r in forbidden):
                continue
            unit, price = sigma, p**e
            for _ in range(3):
                if unit % 3:
                    break
                unit //= 3
                price *= PRICE
            if unit % 3 and character(unit) == 1 and numerator > denominator * price:
                choices[e] = ceil_ratio(SCALE * numerator, denominator * price)
        if len(choices) > 1:
            active[p] = choices
    assert sorted(active) == report["bases"] and len(active) == report["active"]
    assert sum(len(opts) - 1 for opts in active.values()) == report["improving_choices"]
    assert (POWER, PRICE, report["minimum_decimal_digits"]) == (
        report["exponent"],
        report["valuation_price"],
        355,
    )
    paired = set()
    upper = SCALE
    for p, q in report["pairs"]:
        assert p != q and p not in paired and q not in paired
        paired.update([p, q])
        best = max(
            active[p][e] * active[q][f]
            for e, f in product(active[p], active[q])
            if not e or not f or (geometric_mod(p, e, q) and geometric_mod(q, f, p))
        )
        upper = ceil_ratio(upper * best, SCALE**2)
    for p in active.keys() - paired:
        upper = ceil_ratio(upper * max(active[p].values()), SCALE)
    for a in (4, 6, 8, 10, 12):
        u, v = 8, 7
        if a < 12:
            u *= 3 ** (a + 1)
            v *= 3 ** (a + 1) - 1
        assert 3**a * 7**10 * u**POWER * SCALE > 10**354 * PRICE**3 * upper * v**POWER
    print(
        "independent size lower bound exceeds 10^354 using",
        len(active),
        "positive-gain bases",
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    check(json.loads(Path(sys.argv[1]).read_text()))
