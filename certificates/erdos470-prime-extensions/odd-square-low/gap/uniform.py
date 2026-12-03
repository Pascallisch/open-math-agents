"""Check a fixed-rank gap certificate for an odd square or odd squarefree integer."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import ceil, isqrt, prod


@lru_cache(None)
def constant(k, square):
    return ceil(2 * k * (Fraction(3, 2) ** k if square else Fraction(4, 3) ** (k - 1)))


def certify(factors, square):
    k = len(factors)
    C = constant(k, square)
    events = [(p, p, 0) for p, e in factors]
    if square:
        events.extend((p ** (e + 1), p, 1) for p, e in factors)
    events.sort()
    active = {p: (1, 1) for p, e in factors}
    exact = {p: ((p ** (e + 1) - 1) // (p - 1), p**e) for p, e in factors}
    N = prod(d for n, d in exact.values())
    S = prod(n for n, d in exact.values())
    processed = 0
    num = den = 1
    for z, p, step in events:
        if z > C * den:
            break
        old_num, old_den = active[p]
        n, d = (p, p - 1) if square and step == 0 else exact[p]
        new_den = den // old_den * d
        assert new_den <= C * den * den
        num = num // old_num * n
        den = new_den
        active[p] = (n, d)
        processed += 1
    A = Fraction(num, den)
    I = Fraction(S, N)
    assert abs(num - 2 * den) >= 1
    assert den <= C ** ((1 << processed) - 1)
    if processed < len(events):
        z = events[processed][0]
        bound = (
            Fraction(k) * Fraction(3, 2) ** k
            if square
            else Fraction(k) * Fraction(4, 3) ** (k - 1)
        ) / z
        assert abs(I - A) <= bound < Fraction(1, 2 * den)
    else:
        assert A == I
    assert 2 * den * abs(S - 2 * N) >= N
    return processed, len(events)


def controls():
    primes = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
    ct = Counter()
    for k in (1, 2, 3, 4, 5):
        for ps in combinations(primes, k):
            for square, exps in [
                (False, [(1,) * k]),
                (True, product((2, 4, 12), repeat=k)),
            ]:
                for es in exps:
                    n, t = certify(tuple(zip(ps, es)), square)
                    ct["squares" if square else "squarefree"] += 1
                    ct["early" if n < t else "exact"] += 1
    for fs in (
        ((3, 400), (7, 22), (1009, 8)),
        ((3, 24), (13, 100), (1000003, 32)),
        ((1000003, 2),),
    ):
        certify(fs, True)
    # Verify the index formula on every odd square and squarefree integer up to 20000 by direct divisor sums.
    for n in range(3, 20001, 2):
        v = n
        fs = []
        for p in range(3, isqrt(n) + 1, 2):
            if p * p > v:
                break
            if v % p == 0:
                e = 0
                while v % p == 0:
                    e += 1
                    v //= p
                fs.append((p, e))
        if v > 1:
            fs.append((v, 1))
        if not (all(e == 1 for p, e in fs) or all(e % 2 == 0 for p, e in fs)):
            continue
        s = sum(
            d + (0 if d * d == n else n // d)
            for d in range(1, isqrt(n) + 1)
            if n % d == 0
        )
        assert s == prod((p ** (e + 1) - 1) // (p - 1) for p, e in fs)
        certify(tuple(fs), all(e % 2 == 0 for p, e in fs))
        ct["direct_sigma"] += 1
    print(dict(ct))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    controls()
