"""Independently check crossing endpoints, extended ranks, and the small-block norm tests."""

from math import gcd, isqrt, prod
from pathlib import Path
import json
import sys


def legendre_prime(d, p):
    u = pow(d, (p - 1) // 2, p)
    return 1 if u == 1 else -1 if u == p - 1 else 0


def jacobi(a, b):
    assert b > 0 and b % 2
    sign = 1
    a %= b
    while a:
        while a % 2 == 0:
            a //= 2
            if b % 8 in (3, 5):
                sign = -sign
        if a % 4 == b % 4 == 3:
            sign = -sign
        a, b = b % a, a
    return sign if b == 1 else 0


def check_small_blocks():
    # S_d = sigma(7^(d-1)); periodicity of (7^d,S_d) proves these tests at every d.
    for modulus, D, period, expected in (
        (120, -30, 12, {1, 11}),
        (40, -10, 4, {1}),
    ):
        start = pow(7, period, modulus)
        assert start == 1 and ((7**period - 1) // 6) % modulus == 0
        for d in range(1, period + 1, 2):
            if D == -30 and d % 3 == 0:
                continue
            s = (7**d - 1) // 6
            assert gcd(s, -D) == 1
            assert (jacobi(D, s) == 1) == (d in expected)
    assert pow(7, 2, 19) + 7 + 1 == 19
    assert legendre_prime(-30, 19) == -1
    # A candidate uses 109 to at least the 22nd power if 109 occurs.
    # A value 0 requests the Jacobi character of the unramified part of the whole block.
    for p, witnesses in (
        (7, (19, 2801, 4733, 19)),
        (109, (7, 191, 281, 7, 9967, 292631, 7, 0, 1787, 7)),
        (137, (7, 0, 8933, 7)),
        (139, (499, 41, 2857, 19)),
        (149, (7, 691, 0, 7)),
    ):
        for e, r in enumerate(witnesses, 1):
            s = (p ** (2 * e + 1) - 1) // (p - 1)
            if r:
                assert r >= 2 and all(r % k for k in range(2, isqrt(r) + 1))
                assert s % r == 0 and (r == 7 or legendre_prime(-30, r) == -1)
            else:
                while s % 3 == 0:
                    s //= 3
                assert gcd(s, 30) == 1 and jacobi(-30, s) == -1


def admissible_small(p, d):
    n = p * p + p + 1
    r = 3
    while r * r <= n:
        if n % r == 0:
            if r == 7 or (r != 3 and legendre_prime(d, r) != 1):
                return False
            while n % r == 0:
                n //= r
        r += 2
    return n == 1 or n == 3 or (n != 7 and legendre_prime(d, n) == 1)


def verify(path, limit, answers):
    codes = dict(eligible=0)
    data = {
        5: (1, set()),
        15: (2, {13}),
        23: (4, {17}),
        45: (1, {19, 31, 43}),
        135: (2, {109}),
    }
    vals = {E: ([], []) for E in data}
    small = {}
    with path.open() as handle:
        for line in handle:
            p, flags = map(int, line.split())
            codes["eligible"] += 1
            if p <= 20000:
                small[p] = flags
            for E, (bit, exceptions) in data.items():
                if flags & bit and (p > E or p in exceptions):
                    vals[E][int(p % 3 == 1)].append(p)
    for p in range(11, min(20000, limit) + 1, 2):
        if all(p % j for j in range(2, isqrt(p) + 1)):
            direct = sum(
                1 << i for i, d in enumerate((-10, -30, -46)) if admissible_small(p, d)
            )
            assert direct == small.get(p, 0)
    for item in answers:
        E = item["E"]
        count = {5: 0, 15: 1, 23: 0, 45: 2, 135: 3}[E] - item["j"]
        ordinary, special = vals[E]
        initial = special[:count]
        assert initial == item["special"]
        if "crosses_at" in item:
            selected = initial + ordinary[: item["minimum"] - count]
            p = selected.pop()
            a = 7 * prod(t * t + t + 1 for t in selected)
            b = 8 * prod(t * t for t in selected)
            assert (
                p == item["crosses_at"] and a <= b and a * (p * p + p + 1) > b * p * p
            )
        else:
            # Exact products in blocks of 256, rounded only between blocks at a binary scale.
            q = 1 << 256
            hi = 7 * q // 4
            lo = hi
            selected = initial + ordinary
            for i in range(0, len(selected), 256):
                piece = selected[i : i + 256]
                a = prod(t * t + t + 1 for t in piece)
                b = prod(t * t for t in piece)
                hi = -((-hi * a) // b)
                lo = lo * a // b
            used, extra = len(selected), item["extra"]
            assert used == item["used"] and item["minimum"] == used + extra + 1
            b = limit
            while b % 6 != 5:
                b -= 1
            assert (b + 6 * extra) * hi**6 <= b * (2 * q) ** 6
            assert (b + 6 * (extra + 1)) * lo**6 > b * (2 * q) ** 6
    print("verified", len(answers), "rows and", codes["eligible"], "mask records")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    check_small_blocks()
    verify(
        Path(sys.argv[1]),
        int(sys.argv[2]),
        [json.loads(s) for s in Path(sys.argv[3]).read_text().splitlines()],
    )
