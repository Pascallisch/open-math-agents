"""Rebuild each stopped rational approximation without fractions or incremental products."""

from collections import Counter
from itertools import combinations, product
from math import gcd, prod


def check(data):
    primes, exponents = zip(*data)
    k = len(primes)
    powers = [p**e for p, e in data]
    sums = [sum(p**i for i in range(e + 1)) for p, e in data]
    N, S = prod(powers), prod(sums)
    events = sorted([p for p in primes] + [p ** (e + 1) for p, e in data if e > 3])
    L = prod(min(e + 1, 4) for e in exponents)
    stops = []
    for i, z in enumerate(events):
        U = D = weight = 1
        active = []
        for j, (p, e) in enumerate(data):
            if p >= z:
                continue
            if e <= 3 or p ** (e + 1) < z:
                U *= sums[j]
                D *= powers[j]
                weight *= min(e + 1, 4)
            else:
                U *= p
                D *= p - 1
                weight *= 2
                active.append(p)
        if active:
            q = max(active)
            assert U % q == 0 and 2 * D % q and U != 2 * D
        elif U == 2 * D:
            assert (
                N % D == 0
                and gcd(D, N // D) == 1
                and S - 2 * N == 2 * D * (S // U - N // D)
            )
            return "unitary divisor"
        if z > 5 * k * D:
            # Bernoulli bounds, with all denominators cleared.
            assert U * N * (z - k) <= S * D * z and S * D * (z - k) <= U * N * z
            if U < 2 * D:
                assert 2 * S * D <= N * (4 * D - 1)
            else:
                assert D >= 2 and 2 * S * D >= N * (4 * D + 1)
            assert N <= 2 * D * abs(S - 2 * N)
            stops.append(i)
            break
        assert 5 * k * D <= (5 * k) ** weight
    if not stops:
        assert N <= (5 * k) ** (L - 1)
        return "last event"
    assert D <= (5 * k) ** (weight - 1) and weight <= L
    return "relative gap"


def exception_controls():
    count = 0
    for h in (6, 28, 496, 8128):
        assert sum(d for d in range(1, h + 1) if h % d == 0) == 2 * h
        for t in range(1, 250):
            if gcd(h, t) != 1:
                continue
            divs = [d for d in range(1, t + 1) if t % d == 0]
            E = 2 * h * (sum(divs) - t)
            if t == 1:
                assert E == 0
            elif len(divs) == 2:
                assert E == 2 * h
            else:
                assert E > 2 * h and 4 * h * h * t <= (E - 2 * h) ** 2
            count += 1
    return count


def run():
    counts = Counter()
    for ps in combinations((3, 5, 7, 11, 13, 19, 23, 29, 31), 5):
        for es in product((1, 2, 7), repeat=5):
            counts[check(tuple(zip(ps, es)))] += 1
    # Positions of the two kinds of event interleave in both directions.
    for data in (
        ((3, 4), (5, 1), (241, 3), (251, 7)),
        ((5, 37), (13, 3), (1009, 2), (1000003, 9)),
    ):
        counts[check(data)] += 1
    print("separate integer-only checks", dict(sorted(counts.items())))
    print("perfect unitary factor controls", exception_controls())


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    run()
