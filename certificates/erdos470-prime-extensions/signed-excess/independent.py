"""Independently search the signed excesses on squarefree prime supports."""

from bisect import bisect_right
from collections import Counter
from functools import lru_cache
from itertools import count
from math import gcd, isqrt, prod
from pathlib import Path
import json

CORNER = 81 * 49
SMALL = (2, 6, 14, 18, 26, 42, 54, 126)
DIRECTORY = Path(__file__).resolve().parent


def geometric(t, power):
    return (t * power - 1) // (t - 1)


def exponents(t, bound):
    current = 81 if t == 3 else 49
    while current <= bound:
        yield current
        current *= t


def is_power(x, base):
    if x < (81 if base == 3 else 49):
        return False
    while x % base == 0:
        x //= base
    return x == 1


def prime(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n) + 1, 2))


def make_sieve(limit):
    odds = bytearray([1]) * ((limit + 1) // 2)
    for d in range(3, isqrt(limit) + 1, 2):
        if odds[d // 2]:
            start = d * d // 2
            odds[start::d] = bytes((len(odds) - 1 - start) // d + 1)
    return [2 * i + 1 for i in range(5, len(odds)) if odds[i]]


@lru_cache(maxsize=64)
def represented_with(p):
    weights = sorted(
        {
            3**i * 7**j * multiplier
            for i in range(5)
            for j in range(3)
            for multiplier in (1, p)
            if 3**i * 7**j * multiplier <= 126
        }
    )
    bits = 1
    for weight in weights:
        bits |= bits << weight
    return {e for e in SMALL if bits & (1 << e)}


def possible(es, B, V, next_prime):
    common = gcd(CORNER * B, V)
    covered = represented_with(next_prime) if next_prime <= 126 else ()
    return tuple(e for e in es if e % common == 0 and e not in covered)


def slices(B, V):
    for diagonal in count(4):
        x, y = 3**diagonal, 7**diagonal
        if geometric(3, x) * geometric(7, y) * V >= 2 * x * y * B:
            break
    for fixed, free, minimum in ((3, 7, 4), (7, 3, 2)):
        for exponent in range(minimum, diagonal):
            x = fixed**exponent
            yield fixed, x, free, B * x, V * geometric(fixed, x)


def ceiling_index(B, V):
    if 6897 * V >= 2 * CORNER * B:
        return 0, 1
    if 7 * V < 8 * B:
        return 7 * V, 4 * B
    assert 7 * V > 8 * B
    top, bottom = 0, 1
    for _, _, t, h, s in slices(B, V):
        limiting = t * s
        denominator = h * (t - 1)
        if limiting > 2 * denominator:
            power = 81 if t == 3 else 49
            if s * geometric(t, power) >= 2 * h * power:
                continue
            while s * geometric(t, t * power) < 2 * h * t * power:
                power *= t
            limiting, denominator = s * geometric(t, power), h * power
        assert limiting < 2 * denominator
        if limiting * bottom > top * denominator:
            top, bottom = limiting, denominator
    return top, bottom


def solve_axes(B, V, es):
    c = 21 * V - 24 * B
    if c <= 0:
        return
    for e in es:
        f = 21 * V * V - c * (V - 12 * e)
        if f <= 0:
            continue
        for base, offset, other, other_offset in (
            (3, 7 * V, 7, 3 * V),
            (7, 3 * V, 3, 7 * V),
        ):
            for power in exponents(base, (isqrt(f) + offset) // c):
                small = c * power - offset
                if small <= 0 or f % small:
                    continue
                q, rem = divmod(f // small + other_offset, c)
                if rem == 0 and is_power(q, other):
                    yield (power, q, e) if base == 3 else (q, power, e)


def solve_critical(B, V, last, es):
    for fixed, x, t, h, s in slices(B, V):
        D = t * s - 2 * (t - 1) * h
        assert D
        for e in es:
            K = (t - 1) * (2 * h * s - e * D)
            bound = (s - 1) // D if D > 0 else (K - s) // (-D)
            for z in exponents(t, bound):
                denom = s - D * z
                assert denom > 0
                q, rem = divmod(t * s * z - s - (t - 1) * e, denom)
                if rem == 0 and q > last and prime(q):
                    yield (x, z, q, e) if fixed == 3 else (z, x, q, e)


def self_test():
    for a, b, fs in (
        (4, 2, (11, 13)),
        (5, 3, (17, 19, 23)),
        (4, 2, (11, 19, 23)),
        (4, 2, (11, 19, 503)),
    ):
        x, y = 3**a, 7**b
        B, V = prod(fs), prod(p + 1 for p in fs)
        e = geometric(3, x) * geometric(7, y) * V - 2 * x * y * B
        if (
            21 * V > 24 * B
            and min((21 * V - 24 * B) * x - 7 * V, (21 * V - 24 * B) * y - 3 * V) > 0
        ):
            assert (x, y, e) in set(solve_axes(B, V, (e,)))
        if fs[:-1] == (11, 19):
            assert (x, y, fs[-1], e) in set(solve_critical(209, 240, 19, (e,)))
    assert (81, 49, 23562) in set(solve_axes(143, 168, (23562,)))
    assert prime(665311) and not prime(121)
    assert set(SMALL).isdisjoint(represented_with(127))


def search(k, table):
    es = SMALL + tuple(-d for d in range(2, 9 * (5 - k), 2))
    counts = Counter()
    hits = set()

    def accept(fs, x, y, e):
        n = prod(fs) * x * y
        sigma = geometric(3, x) * geometric(7, y) * prod(p + 1 for p in fs)
        assert sigma - 2 * n == e and all(prime(p) for p in fs)
        if e > 0:
            (DIRECTORY / "ALERT-independent.json").write_text(
                json.dumps(
                    {
                        "primes": fs,
                        "x": str(x),
                        "y": str(y),
                        "n": str(n),
                        "sigma": str(sigma),
                        "excess": e,
                    }
                )
                + "\n"
            )
            raise ArithmeticError("Positive candidate found. Verify the witness.")
        hits.add((fs, x, y, e))

    def extend(fs, B, V, remaining, active):
        counts["prefixes"] += 1
        n, d = ceiling_index(B, V)
        if n == 0:
            return
        last = fs[-1] if fs else 7
        if remaining == 1 and 7 * V > 8 * B:
            counts["diagonal_terminals"] += 1
            for x, y, q, e in solve_critical(B, V, last, active):
                if e in possible((e,), B * q, V * (q + 1), q):
                    accept(fs + (q,), x, y, e)
            return
        # Since p >= 1, (1+1/p)^r <= 1 + (2^r-1)/p.
        missing = max(0, -min(active))
        limit = ((2**remaining - 1) * n * CORNER * B + missing * d) // (
            (2 * d - n) * CORNER * B
        )
        assert limit <= table[-1], (fs, limit)
        for pi in range(bisect_right(table, last), bisect_right(table, limit)):
            p = table[pi]
            if (
                n * CORNER * B * (p + 1) ** remaining + missing * d
                < 2 * d * CORNER * B * p**remaining
            ):
                break
            next_B, next_V = B * p, V * (p + 1)
            keep = possible(active, next_B, next_V, p)
            if not keep:
                continue
            if remaining > 1:
                extend(fs + (p,), next_B, next_V, remaining - 1, keep)
                continue
            counts["ordinary_supports"] += 1
            for x, y, e in solve_axes(next_B, next_V, keep):
                accept(fs + (p,), x, y, e)

    extend((), 1, 1, k, es)
    print(
        "rank", k, "signed solutions", sorted(hits), "counts", dict(counts), flush=True
    )


if __name__ == "__main__":
    if not __debug__ or (DIRECTORY / "ALERT-independent.json").exists():
        raise SystemExit("Check the alert and run with assertions enabled.")
    self_test()
    table = make_sieve(2_100_000)
    for k in range(1, 6):
        search(k, table)
