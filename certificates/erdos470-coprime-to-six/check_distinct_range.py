"""Exclude four distinct new primes with p >= 3,100,000 by integer arithmetic."""

from collections import Counter
from math import gcd, isqrt, prod
from bisect import bisect_right

M = 139013220150805
S = 278026164633600
LOWER = 3100000
UPPER = 4034221


def prime_list(n):
    sieve = bytearray([1]) * ((n + 1) // 2)
    sieve[0] = 0
    for p in range(3, isqrt(n) + 1, 2):
        if sieve[p // 2]:
            j = p * p // 2
            sieve[j::p] = bytes((len(sieve) - 1 - j) // p + 1)
    return [2] + [2 * i + 1 for i, flag in enumerate(sieve) if flag]


def product_tree(values):
    level = list(values)
    while len(level) > 1:
        level = [
            level[i] * level[i + 1] if i + 1 < len(level) else level[i]
            for i in range(0, len(level), 2)
        ]
    return level[0] if level else 1


def cube_root(n):
    lo, hi = 0, 1 << ((n.bit_length() + 2) // 3)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**3 <= n:
            lo = mid
        else:
            hi = mid
    return lo


def check(lower=LOWER, upper=UPPER):
    if not __debug__:
        raise RuntimeError("Enable assertions")
    counts = Counter()
    rows = []
    small_product = prod(prime_list(200))
    for p in prime_list(upper):
        if p < lower:
            continue
        counts["primes"] += 1
        m, sigma = M * p, S * (p + 1)
        common = gcd(2 * m, sigma)
        assert common % 10 == 0
        if common != 10:
            continue
        counts["gcd10"] += 1
        h = 2 * m * p * p - sigma * (p + 1) ** 2
        assert h > 0
        low = (p + 1) ** 3
        high = p * p * (sigma * (p + 1) ** 2 - 10) // h
        a, b = 2 * m // 10, sigma // 10
        first = low + (-pow(a, -1, b) - low) % b
        for t in range(first, high + 1, b):
            counts["products"] += 1
            if gcd(small_product, t) == 1:
                rows.append((p, t))
    print("Survivors", len(rows), flush=True)
    ceiling = cube_root(max(t for p, t in rows))
    primes = [q for q in prime_list(ceiling) if q > lower]
    target = product_tree(t for p, t in rows)
    # Each gcd identifies exactly which primes in its block divide any product.
    common = []
    for i in range(0, len(primes), 256):
        block = primes[i : i + 256]
        overlap = gcd(target, prod(block))
        if overlap > 1:
            common.extend(q for q in block if overlap % q == 0)
    print("Shared possible first primes", len(common), "ceiling", ceiling, flush=True)
    all_common = product_tree(common)
    for p, t in rows:
        d = gcd(t, all_common)
        if d == 1:
            continue
        for q in common[bisect_right(common, p) : bisect_right(common, cube_root(t))]:
            if d % q:
                continue
            counts["first_factors"] += 1
            # A genuine completion would give (q+1)(r+1)(s+1) as this quotient.
            assert (2 * M * p * t + 10) % (S * (p + 1) * (q + 1)) != 0, (p, q, t)
    print(lower, upper, dict(counts), flush=True)


if __name__ == "__main__":
    check()
