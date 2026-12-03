"""Find the smallest attainable positive surplus of the saturated seed in the relaxed prime family."""

from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path
import json

api = run_path(str(Path(__file__).resolve().with_name("finite_axes.py")))
A, B = api["NUM"], api["DEN"]


def allowed(n):
    return (
        n > 19
        and n % 3 == 1
        and 18 % gcd(2 * 3969 * api["B"] * n, 183 * 381 * (n + 1)) == 0
    )


def probable(n):
    # Failure gives a composite. A pass enlarges the upper bound on allowed q.
    if not allowed(n):
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == p:
            return True
        if n % p == 0:
            return False
    odd = n - 1
    shift = 0
    while odd % 2 == 0:
        odd //= 2
        shift += 1
    for base in (2, 3, 5, 7):
        x = pow(base, odd, n)
        if x in (1, n - 1):
            continue
        for _ in range(shift - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def max_q(p, n, gap):
    q = (n * (p + 1) - 1) // (gap * p - n)
    q -= (q - 1) % 3
    while q > p and not probable(q):
        q -= 3
    return q


def run():
    best = Fraction(1)
    winner = ()
    checked = 0
    blocks = 0

    def update(r, p):
        nonlocal best, winner, checked
        n = A * (r + 1)
        d = B * r
        gap = 2 * d - n
        q = max_q(p, n, gap)
        checked += 1
        if q <= p:
            return
        den = d * p * q
        surplus = n * (p + 1) - (gap * p - n) * q
        assert surplus > 0
        score = Fraction(den, surplus)
        if score > best:
            best, winner = score, (r, p, q)

    # Seed a lower bound; primality of the final maximizer is certified separately.
    update(44371, 1082812153)
    assert best > 10**29
    last_r = 20
    while A * (last_r + 1) ** 3 > 2 * B * last_r**3:
        last_r += 1
    for r in range(21, last_r):
        if not api["good"](r):
            continue
        n = A * (r + 1)
        d = B * r
        gap = 2 * d - n
        if gap < 0:
            assert d < best
            continue
        assert gap
        hi = (n + isqrt(2 * d * n)) // gap
        assert d * min(hi, n // gap) < best
        lo = max(r + 1, n // gap + 1)

        def could(p):
            return d * p * n * (p + 1) * best.denominator > best.numerator * (
                gap * p - n
            )

        todo = [(lo, hi)] if lo <= hi else []
        while todo:
            first, last = todo.pop()
            # On p>n/gap the denominator upper bound is convex.
            if not (could(first) or could(last)):
                continue
            if last - first > 127:
                middle = (first + last) // 2
                todo.extend(((middle + 1, last), (first, middle)))
                continue
            blocks += 1
            for p in range(first + (1 - first) % 3, last + 1, 3):
                if could(p) and allowed(p) and api["prime"](p):
                    update(r, p)
    D = best

    def max_exponent(t):
        i = 0
        while t ** (i + 2) * D.denominator < 7 * D.numerator:
            i += 1
        return i

    print(
        json.dumps(
            dict(
                primes=winner,
                reciprocal_numerator=best.numerator,
                reciprocal_denominator=best.denominator,
                final_prime_lookups=checked,
                short_blocks=blocks,
                a_max=max_exponent(3),
                b_max=max_exponent(7),
            ),
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    run()
