"""Find the first nonprimitive odd excess, with optional square and 5-free conditions."""

from bisect import bisect_right
from math import isqrt
import json

CLASSES = (
    (False, False, 138),
    (False, True, 2730),
    (True, False, 921),
    (True, True, 5541921),
)


def primes(n):
    flag = bytearray([1]) * (n + 1)
    for p in range(2, isqrt(n) + 1):
        if flag[p]:
            flag[p * p :: p] = bytes((n - p * p) // p + 1)
    return [p for p in range(3, n + 1, 2) if flag[p]]


def sigma(g):
    n = g
    s = 1
    p = 3
    while p * p <= n:
        if n % p == 0:
            block = 1
            while n % p == 0:
                n //= p
                block = 1 + p * block
            s *= block
        p += 2
    return s * (1 + n if n > 1 else 1)


def run(square, no5, H):
    grouped = []
    for x in range(1, (isqrt(H) if square else H) + 1, 2):
        if no5 and x % 5 == 0:
            continue
        g = x * x if square else x
        s = sigma(g)
        d = 2 * g - s
        if s > H:
            continue
        assert d != 0
        high = (2 * g - 1) // d if d > 0 else (H - s) // (-d)
        if high >= 3:
            grouped.append((g, s, high))
    ps = primes(max(hi for g, s, hi in grouped))
    rows = []
    for g, s, hi in grouped:
        for p in ps[: bisect_right(ps, hi)]:
            if g % p == 0 or (no5 and p == 5):
                continue
            e = 0
            E = s - 2 * g
            power = 1
            if square:
                e = 1
                E = p * E + s
                power = p
            while E < 0:
                E = p * E + s
                e += 1
                power *= p
                if square:
                    E = p * E + s
                    e += 1
                    power *= p
            value = p * E + s
            if value <= H:
                rows.append((value, g * power * p, p, g, e, E))
    best = min(row[0] for row in rows)
    winners = sorted(row for row in rows if row[0] == best)
    print(
        json.dumps(dict(square=square, no5=no5, cap=H, minimum=best, winners=winners)),
        flush=True,
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    for params in CLASSES:
        run(*params)
