"""Independently detect forbidden polynomial divisors with progressions and reciprocity."""

from math import isqrt
import sys


def primes(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[0:2] = bytes(2)
    for v in range(2, isqrt(limit) + 1):
        if flags[v]:
            flags[v * v :: v] = bytes((limit - v * v) // v + 1)
    return [i for i in range(2, limit + 1) if flags[i]]


def character(d, n):
    # The odd part of |d| is squarefree. The arguments in this calculation are coprime.
    assert n & 1
    value = (-1 if n % 4 == 3 else 1) * (-1 if n % 8 in (3, 5) else 1)
    for p in {10: (5,), 30: (3, 5), 46: (23,)}[-d]:
        r = pow(n % p, (p - 1) // 2, p)
        if r == 0:
            return 0
        if r != 1:
            value *= -1
        if n % 4 == p % 4 == 3:
            value *= -1
    return value


def roots(r):
    # For r=1 mod 3, a nontrivial cubic root of unity and its conjugate.
    g = 2
    while pow(g, (r - 1) // 3, r) == 1:
        g += 1
    a = pow(g, (r - 1) // 3, r)
    assert (a * a + a + 1) % r == 0
    return a, r - 1 - a


def main(limit):
    ps = primes(limit + 1)
    ds = (-10, -30, -46)
    possible = [bytearray([1]) * (limit + 1) for _ in ds]
    for r in ps:
        if r % 3 != 1:
            continue
        blocked = [i for i, d in enumerate(ds) if r == 7 or character(d, r) != 1]
        if not blocked:
            continue
        for a in roots(r):
            zeros = bytes((limit - a) // r + 1)
            for i in blocked:
                possible[i][a::r] = zeros
    for p in ps:
        if p < 11 or p > limit:
            continue
        h = p * p + p + 1
        if h % 3 == 0:
            h //= 3
        # A remaining factor above limit+1 occurs only once and is unique.
        mask = sum(
            1 << i for i, d in enumerate(ds) if possible[i][p] and character(d, h) == 1
        )
        if mask:
            print(p, mask)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    main(int(sys.argv[1]))
