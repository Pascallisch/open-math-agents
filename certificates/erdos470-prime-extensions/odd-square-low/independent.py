"""Check the square-rank tables by direct residue swaps and a prime-by-prime dynamic program."""

from fractions import Fraction
from itertools import accumulate
from math import gcd, prod, isqrt
from pathlib import Path

LIMIT = 100
targets = (5, 15, 23, 45, 135)
caps = (0, 1, 2, 3, 5, 10)


def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p) + 1))


def v3(z):
    result = 0
    while z % 3 == 0:
        z //= 3
        result += 1
    return result


def compatible(E, p):
    if p > E:
        return True
    bits = 1
    for v in range(1, E + 1):
        if 3969 * p % v == 0:
            bits |= bits << v
    return not ((bits >> E) & 1)


def index(p):
    return Fraction(p * p + p + 1, p * p)


def optimal_parities(pool, n):
    A = prod(map(index, pool[:n]), start=Fraction(1))
    parity = sum(p % 4 == 1 for p in pool[:n]) % 2
    result = {parity: A}
    for c in (1, 3):
        selected = [p for p in pool[:n] if p % 4 == c]
        if not selected:
            continue
        new = next(p for p in pool[n:] if p % 4 != c)
        alternative = A * index(new) / index(selected[-1])
        result[1 - parity] = max(result.get(1 - parity, 0), alternative)
    return result


def squared_counts(primes):
    for E in targets:
        # Directly evaluate sigma(p^2), not residue classes, to build both prime pools.
        valid = [p for p in primes if compatible(E, p) and (p * p + p + 1) % 7]
        groups = (
            [p for p in valid if (p * p + p + 1) % 3],
            [p for p in valid if (p * p + p + 1) % 3 == 0],
        )
        assert min(map(len, groups)) > 2 * LIMIT
        assert all(v3(p * p + p + 1) == 1 for p in groups[1])
        for j in range(v3(E) + 1):
            c = v3(E) - j
            special = optimal_parities(groups[1], c)
            for k in range(c, LIMIT + 1):
                ordinary = optimal_parities(groups[0], k - c)
                if any(
                    7 * u * v > 8 and (-1) ** (x + y) % 4 == (E + 2) % 4
                    for x, u in special.items()
                    for y, v in ordinary.items()
                ):
                    print("squared", E, j, k)
                    break
            else:
                raise ArithmeticError("Increase the prime tables.")


def trade_counts(primes):
    eligible = [p for p in primes if compatible(135, p)]
    categories = [[], [], []]
    for p in eligible:
        sig = p * p + p + 1
        categories[2 if sig % 7 == 0 else v3(sig)].append(p)
    assert min(map(len, categories)) >= LIMIT
    # No solution to any bounded optimization needs a prime beyond the first LIMIT in its category.
    finite = sorted(p for group in categories for p in group[:LIMIT])
    best = {(0, 0, 0): Fraction(1)}
    for p in finite:
        sig = p * p + p + 1
        ordinary = index(p)
        sat = Fraction(p, p - 1)
        next_best = dict(best)
        for (k, u, t), value in best.items():
            if k == LIMIT:
                continue
            if u < max(caps):
                key = (k + 1, u + 1, t)
                candidate = value * sat
                if candidate > next_best.get(key, 0):
                    next_best[key] = candidate
            v = v3(sig)
            if sig % 7 and t + v <= 3:
                key = (k + 1, u, t + v)
                candidate = value * ordinary
                if candidate > next_best.get(key, 0):
                    next_best[key] = candidate
        best = next_best
    for j in range(4):
        for cap in caps:
            result = min(
                k
                for (k, u, s), v in best.items()
                if u <= cap and s <= 3 - j and 7 * v > 8
            )
            print("budget", j, cap, result)
    z = Fraction(1)
    for i, p in enumerate(eligible, 1):
        z *= Fraction(p, p - 1)
        if 7 * z > 8:
            print("unrestricted", i)
            break


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required.")
    primes = [p for p in range(11, 30001, 2) if prime(p)]
    squared_counts(primes)
    trade_counts(primes)
