"""Test the rational gap certificate at every stage and compare direct divisor sums."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, prod


def check(factors, *, inspect_every_stage=False):
    primes = [p for p, e in factors]
    assert len(set(primes)) == len(primes) and all(
        p >= 3 and p % 2 and e >= 1 for p, e in factors
    )
    k = len(factors)
    C = 5 * k
    exact = {p: ((p ** (e + 1) - 1) // (p - 1), p**e) for p, e in factors}
    N = prod(d for a, d in exact.values())
    sigma = prod(a for a, d in exact.values())
    I = Fraction(sigma, N)
    growth = prod(min(e + 1, 4) for p, e in factors)
    events = []
    for p, e in factors:
        if e <= 3:
            events.append((p, p, "exact", e + 1))
        else:
            events.extend(((p, p, "limit", 2), (p ** (e + 1), p, "complete", 2)))
    events.sort()
    current = {p: (1, 1) for p in primes}
    completed = set()
    limits = set()
    D = 1
    steps = 1
    outcome = None
    for index in range(len(events) + 1):
        numerator = prod(n for n, d in current.values())
        assert D == prod(d for n, d in current.values())
        A = Fraction(numerator, D)
        if limits:
            p = max(limits)
            assert numerator % p == 0 and (2 * D) % p != 0 and A != 2
        else:
            h = prod(exact[p][1] for p in completed)
            s = prod(exact[p][0] for p in completed)
            assert N % h == 0 and gcd(h, N // h) == 1 and A == Fraction(s, h)
            if A == 2 and outcome is None:
                outcome = "perfect divisor"
                assert sigma - 2 * N == 2 * h * (sigma // s - N // h)
        if outcome is None:
            assert D <= C ** (steps - 1)
        if index == len(events):
            assert A == I and D == N and steps == growth
            if outcome is None:
                outcome = "all factors"
                assert N <= C ** (growth - 1)
            break
        z, p, action, multiplier = events[index]
        if inspect_every_stage or (outcome is None and z > C * D):
            low = Fraction(z - 1, z) ** k
            assert A * low <= I <= A / low
        if outcome is None and z > C * D:
            assert abs(I - 2) >= Fraction(1, 2 * D)
            assert N <= 2 * abs(sigma - 2 * N) * C ** (growth - 1)
            outcome = "early gap"
            if not inspect_every_stage:
                break
        current[p] = (p, p - 1) if action == "limit" else exact[p]
        if action == "limit":
            limits.add(p)
        else:
            limits.discard(p)
            completed.add(p)
        new_D = prod(d for n, d in current.values())
        assert new_D <= D * z ** (multiplier - 1)
        D = new_D
        steps *= multiplier
    return outcome


def odd_factorizations(bound):
    smallest = list(range(bound + 1))
    for p in range(3, isqrt(bound) + 1, 2):
        if smallest[p] == p:
            for n in range(p * p, bound + 1, 2 * p):
                if smallest[n] == n:
                    smallest[n] = p
    for n in range(3, bound + 1, 2):
        t = n
        factors = []
        while t > 1:
            p = smallest[t]
            e = 0
            while t % p == 0:
                t //= p
                e += 1
            factors.append((p, e))
        yield n, tuple(factors)


def test():
    ct = Counter()
    for k in range(1, 5):
        for ps in combinations((3, 5, 7, 11, 13, 17, 19, 23), k):
            for es in product((1, 2, 3, 5), repeat=k):
                fs = tuple(zip(ps, es))
                ct[check(fs, inspect_every_stage=True)] += 1
                ct["constructed"] += 1
    for n, fs in odd_factorizations(60000):
        sigma = sum(
            d + (n // d if d * d != n else 0)
            for d in range(1, isqrt(n) + 1)
            if n % d == 0
        )
        assert sigma == prod((p ** (e + 1) - 1) // (p - 1) for p, e in fs)
        ct[check(fs)] += 1
        ct["direct divisor sums"] += 1
    for fs in (
        ((3, 150), (7, 37), (1000003, 2)),
        ((3, 4), (5, 1), (7, 2), (11, 3), (157, 61)),
        ((1000003, 15),),
    ):
        ct[check(fs, inspect_every_stage=True)] += 1
        ct["large exponents or primes"] += 1
    print(dict(sorted(ct.items())))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    test()
