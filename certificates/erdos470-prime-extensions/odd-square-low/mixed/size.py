"""Lower-bound the size of an excess-135 weird multiple of 3969 by a weighted index."""

from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
import json

jacobi = run_path(str(Path(__file__).resolve().parent.parent / "norm/verify.py"))[
    "jacobi"
]
POWER = 10107
PRICE = 2**45
PAIRS = [(139, 199), (163, 593)]


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def improving_choices(p, forbidden):
    numerator, denominator = p**POWER, (p - 1) ** POWER
    assert numerator <= denominator * p**72
    choices = [(Fraction(1), 1)]
    for e in range(2, 72, 2):
        x = p**e
        sigma = (p * x - 1) // (p - 1)
        if gcd(sigma, forbidden) != 1:
            continue
        w, unit = 0, sigma
        while unit % 3 == 0:
            w += 1
            unit //= 3
        if w > 3 or jacobi(-30, unit) != 1:
            continue
        cost = x * PRICE**w
        if numerator > denominator * cost:
            choices.append((Fraction(numerator, denominator * cost), sigma))
    return choices


def run():
    forbidden = 35 * prod(
        r for r in range(7, 100000, 2) if prime(r) and pow(-30, r // 2, r) == r - 1
    )
    assert 2001 ** (POWER - 2) <= 2000**POWER
    options = {}
    for p in range(109, 2001, 2):
        if (p == 109 or p > 135) and prime(p):
            choices = improving_choices(p, forbidden)
            if len(choices) > 1:
                options[p] = choices
    active = sorted(options)
    states = sum(len(row) - 1 for row in options.values())
    upper_factors = []
    for p, q in PAIRS:
        first, second = options.pop(p), options.pop(q)
        joint = max(
            u * v
            for (u, s), (v, t) in product(first, second)
            if s == 1 or t == 1 or (s % q and t % p)
        )
        assert joint < max(u for u, _ in first) * max(v for v, _ in second)
        upper_factors.append(joint)
    upper_factors.extend(
        max(gain for gain, _ in choices) for choices in options.values()
    )
    # Avoid reducing one huge fraction; only comparisons of integers are needed.
    n = 7**10 * 8**POWER * prod(r.denominator for r in upper_factors)
    d = PRICE**3 * 7**POWER * prod(r.numerator for r in upper_factors)
    for a in (4, 6, 8, 10):
        x = 3 ** (a + 1)
        assert n * 3**a * x**POWER > 10**354 * d * (x - 1) ** POWER
    assert n * 3**12 > 10**354 * d
    print(
        json.dumps(
            dict(
                exponent=POWER,
                valuation_price=PRICE,
                minimum_decimal_digits=355,
                active=len(active),
                bases=active,
                improving_choices=states,
                pairs=PAIRS,
            ),
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    run()
