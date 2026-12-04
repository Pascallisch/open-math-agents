"""Finite small-prime cases left by the four-divisor count."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, prod


def prime(n):
    return n >= 2 and all(n % t for t in range(2, isqrt(n) + 1))


def powers(r, stop):
    out = [1]
    while out[-1] * r <= stop:
        out.append(out[-1] * r)
    return out


def small_parts(p):
    bases = [r for r in range(3, p, 2) if prime(r)]
    outside = [r for r in range(p + 2, p + 40, 2) if prime(r)]
    low = min((2 - F(2, p * p) - F(1, p)) * (1 - F(1, p)),
              2 - F(2, p) - F(2, outside[0]))
    # At most three powers of each base can exceed p.
    exponent_sets = [range(len(powers(r, p)) + 3) for r in bases]
    survivors = []
    for exponents in product(*exponent_sets):
        component = prod(r ** e for r, e in zip(bases, exponents))
        cutoff = max([p ** 2] + [r ** e for r, e in zip(bases, exponents)])
        lists = [[r ** i for i in range(e + 1)] for r, e in zip(bases, exponents)]
        ds = [prod(factors) for factors in product(*lists)]
        bottom = sum(d <= p for d in ds)
        counted = [d for d in ds if p < d <= cutoff]
        if len(counted) > 3 or any(4 * d <= p * p for d in counted):
            continue
        for n in range(4):
            if len(counted) + bottom * n > 3:
                continue
            upper = F(sum(ds), component) * prod(F(r, r - 1) for r in outside[:n])
            if upper > low:
                survivors.append((component, n))
    return survivors


expected = {5: [(1, 3), (3, 0), (3, 1), (9, 0), (9, 1), (27, 0), (81, 0)],
            7: [(15, 0), (75, 0)], 11: [], 13: []}
for p, correct in expected.items():
    result = small_parts(p)
    assert result == correct
    print('scarce pairs (C, number of outside primes) at', p, result)


def positive_pure_three(a):
    k = 3 ** a
    pool = [r for r in range(5, k + 1, 2) if prime(r)]
    eligible = 0
    for size in (2, 3):
        for support in combinations(pool, size):
            # More than three J-divisors above 3 already forces the margin.
            for blocks in product(*[powers(r, k)[1:] for r in support]):
                j = prod(blocks)
                ds = [prod(c) for c in product(*[powers(r, b)
                                                 for r, b in zip(support, blocks)])]
                if sum(3 < d <= 3 * k for d in ds) > 3:
                    continue
                sigma = sum(ds)
                surplus = 3 * sigma - 4 * j
                if surplus <= 0 or k * surplus >= sigma:
                    continue
                eligible += 1
                # This is k*(f_k-2), as an exact rational number.
                bias = F((k - 1) * surplus, 2 * j)
                tail = sum(F(3 ** i, d) for d in ds for i in range(1, a + 1)
                           if d > 3 ** i)
                assert bias - tail <= -F(2, 3), (a, j, bias - tail)
    return eligible


for exponent in range(1, 6):
    print('positive sparse p=3 lcms checked at exponent', exponent,
          positive_pure_three(exponent))
