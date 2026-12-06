from fractions import Fraction as F
from itertools import combinations
from math import isqrt, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


primes = [p for p in range(5, 74, 2) if prime(p)]
signs = {-1: 0, 1: 0}
checked = 0
for size in range(8):
    for support in combinations(sorted(set(primes[:13] + [71])), size):
        C, S = prod(p ** 2 for p in support), prod(p * p + p + 1 for p in support)
        D = 2 * C - S
        if D <= 0:
            continue
        for p in (7, 19, 31):
            if p in support:
                continue
            t = D * p - 2 * C
            assert t % 2
            for e in (2, 8):
                U = p ** e
                delta = 2 * C * U - S * sum(p ** j for j in range(e + 1))
                assert (p - 1) * delta == t * U + S
                assert t * (C * U - 2) - C * (p - 1) * delta == -C * S - 2 * t
                if not delta > 0:
                    continue
                Q = F(2 * C * U - 4, delta)
                checked += 1
                w = 2 * C * (p - 1) - t * Q
                assert w * U == S * Q + 4 * (p - 1)
                assert (t % 3 == 0) == (S % 3 == 0)
                if t < 0:
                    signs[-1] += 1
                    assert U < S and D * p * U > 2 * C * (U - 1)
                    assert Q > (p - 1) * U
                    assert (25 * D) ** e > 24 ** e * (2 * C) ** (e - 1)
                else:
                    signs[1] += 1
                    assert Q < F(2 * C * (p - 1), t)
                if e == 2:
                    assert delta == t * (p + 1) + D
                    R = (t * t + D * t + D * D) * (t + D) ** 2 + 4 * t ** 3
                    assert (R + t ** 3 * ((D * p - t) * p ** 2 - 4)) % delta == 0
assert min(signs.values()) > 0
assert 24 ** 56 * 2 ** 49 > 25 ** 56 * 32 ** 8
print(checked, "exact deficient controls, negative/positive t:", signs[-1], signs[1])
