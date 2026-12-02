"""Enumerate squarefree supports, then solve the excess equation for the power of five."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt


@lru_cache(None)
def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def run(width):
    counts = Counter()
    largest_prime_bound = 0
    solutions = []

    def fixed(chosen, m, s, left, X):
        nonlocal largest_prime_bound
        A = (5 * X - 1) * s
        B = 8 * X * m
        D = B - A
        assert D > 0
        if 40 % gcd(A, B):
            return
        if left == 1:
            # Both the quotient and the final coordinate must be integers.
            d = 8 * m - 5 * s
            u, rem = divmod(8 * m * s + 40 * d, d * X + s)
            if rem:
                return
            p, rem = divmod(5 * s - u, d)
            if rem or p <= chosen[-1] or p % 2 == 0 or not prime(p):
                return
            assert X * (5 * s * (p + 1) - 8 * m * p) == s * (p + 1) + 40
            solutions.append((X, chosen + (p,)))
            return

        lower = max(chosen[-1] + 1, A // D + 1)
        upper = (B * left - 1) // D
        if left == 2:
            p0 = lower | 1
            qmax = (A * (p0 + 1) - 40) // (D * p0 - A)
            if qmax <= p0:
                return
            g = gcd(A, D)
            modulus = D // g
            residue = (40 // g * pow(A // g, -1, modulus)) % modulus if modulus > 1 else 0
            low_sum = 2 * p0 + 3
            first = low_sum + (residue - low_sum) % modulus
            # Compare two complete enumerations and take the shorter one.
            projected_width = 2 * qmax + 1 - first
            if projected_width < modulus * min(50_000, max(20, (upper - lower) // 3)):
                counts['sum-projected pairs'] += 1
                for T in range(first, 2 * qmax + 2, modulus):
                    counts['sum candidates'] += 1
                    product = (A * T - 40) // D
                    disc = (T - 1) ** 2 - 4 * product
                    if disc < 0:
                        continue
                    root = isqrt(disc)
                    if root * root != disc or (T - 1 - root) % 2:
                        continue
                    p = (T - 1 - root) // 2
                    q = T - 1 - p
                    if p0 <= p < q and prime(p) and prime(q):
                        solutions.append((X, chosen + (p, q)))
                return

        largest_prime_bound = max(largest_prime_bound, upper)
        for p in range(lower | 1, upper + 1, 2):
            if A * (p + 1) ** left <= B * p ** left:
                break
            if prime(p) and s % p and gcd(p + 1, m) == 1 and s * (p + 1) % 25:
                fixed(chosen + (p,), m * p, s * (p + 1), left - 1, X)

    def visit(chosen, m, s, left):
        nonlocal largest_prime_bound
        counts['prefixes'] += 1
        d = 8 * m - 5 * s
        if left == 0:
            if d >= 0:
                return
            counts['surplus supports'] += 1
            X, rem = divmod(s + 40, -d)
            if rem:
                return
            counts['integral X'] += 1
            if X < 25:
                return
            remaining = X
            while remaining % 5 == 0:
                remaining //= 5
            if remaining == 1:
                solutions.append((X, chosen))
            return
        if d < 0:
            counts['saturated proper prefixes'] += 1
            X = 25
            while X * (-d) < s:
                counts['fixed powers from saturated prefixes'] += 1
                fixed(chosen, m, s, left, X)
                X *= 5
            return
        assert d > 0
        limit = (5 * s - 1) // d if left == 1 else (8 * m * left - 1) // d
        largest_prime_bound = max(largest_prime_bound, limit)
        last = chosen[-1] if chosen else 5
        if left == 1 and limit - last > 5_000:
            counts['long last-prime ranges'] += 1
            X = 25
            while X <= s * (limit + 1) + 40:
                fixed(chosen, m, s, 1, X)
                X *= 5
            return
        for p in range(last + 2, limit + 1, 2):
            if not prime(p) or s % p == 0 or gcd(m, p + 1) > 1 or s * (p + 1) % 25 == 0:
                continue
            if left > 1:
                # All remaining squarefree Euler multipliers decrease with the base.
                u, v, q = 5 * s * (p + 1), 8 * m * p, p
                for _ in range(left - 1):
                    q += 2
                    while not prime(q):
                        q += 2
                    u *= q + 1
                    v *= q
                if u <= v:
                    break
            visit(chosen + (p,), m * p, s * (p + 1), left - 1)

    visit((), 1, 1, width)
    print(width, dict(counts), 'largest prime bound', largest_prime_bound, 'solutions', solutions, flush=True)
    return solutions


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('width', nargs='+', type=int)
    args = parser.parse_args()
    if not __debug__ or min(args.width) < 1:
        parser.error('enable assertions and choose positive support widths')
    for requested in args.width:
        assert not run(requested)
