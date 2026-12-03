"""Test the revised event argument on every odd primitive nondeficient integer up to two million."""

from collections import Counter
from math import prod


def factor(n):
    factors = []
    p = 3
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                e += 1
                n //= p
            factors.append((p, e))
        p += 2
    if n > 1:
        factors.append((n, 1))
    return factors


def check(n, sums, factors):
    c = 5 * len(factors)
    e_total = sums[n // 2] - 2 * n
    assert e_total >= 0
    events = []
    for p, e in factors:
        pe = p**e
        h = p * (pe - 1) // (p - 1)
        assert pe <= h and e_total * h < 2 * n
        assert sums[n // 2] * h == p * sums[(n // p) // 2] * (h + 1)
        if e <= 3:
            events.append((p, p, e, "exact", e + 1))
        else:
            events.extend(((p, p, e, "limit", 2), (pe, p, e, "finish", 2)))
    u = d = weight = 1
    for z, p, e, kind, w in sorted(events):
        assert u != 2 * d and z <= c * d
        previous = d
        pe = p**e
        s = (p * pe - 1) // (p - 1)
        if kind == "limit":
            u *= p
            d *= p - 1
        elif kind == "exact":
            u *= s
            d *= pe
        else:
            u = (u // p) * s
            d = (d // (p - 1)) * pe
        assert d <= previous * z ** (w - 1)
        weight *= w
    assert d == n and u == sums[n // 2]
    assert weight == prod(min(4, e + 1) for p, e in factors)
    assert n <= c ** (weight - 1)


def main():
    limit = 2_000_000
    sums = [1] * (limit // 2)
    for d in range(3, limit, 2):
        for j in range(d // 2, len(sums), d):
            sums[j] += d
    assert sums[945 // 2] == 1920 and sums[1 // 2] == 1
    counts = Counter()
    qualified = set()
    for n in range(3, limit, 2):
        if sums[n // 2] < 2 * n:
            continue
        factors = factor(n)
        # The index increases under divisibility, so the maximal proper divisors suffice.
        if any(sums[(n // p) // 2] >= 2 * (n // p) for p, e in factors):
            continue
        qualified.add(n)
        check(n, sums, factors)
        counts["primitive"] += 1
        counts["large exponents"] += any(e >= 4 for p, e in factors)
        counts["squarefree"] += all(e == 1 for p, e in factors)
    assert {945, 1575}.issubset(qualified) and 2835 not in qualified
    print("odd integers below", limit, "direct divisor-sum checks", dict(counts))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    main()
