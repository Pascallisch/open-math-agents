"""Arithmetic checks of cyclotomic-order.md on actual abundant odd integers."""
from collections import Counter
from functools import cache
from math import gcd, isqrt, lcm, prod
from sympy import divisors, factorint, kronecker_symbol, primerange


@cache
def factors(n):
    return {int(p): int(a) for p, a in factorint(n).items()}


def sigma_power(p, a):
    return (p ** (a + 1) - 1) // (p - 1)


def relative_order(p, q):
    value, order = p % q, 1
    while value != 1:
        value = value * p % q
        order += 1
    return order


def kernel(n):
    return (1 if n > 0 else -1) * prod(p for p, a in factors(abs(n)).items() if a % 2)


def conductor(n):
    part = kernel(n)
    return abs(part if part % 4 == 1 else 4 * part)


def check_integer(n, counts, examples):
    fac = factors(n)
    excess = prod(sigma_power(p, a) for p, a in fac.items()) - 2 * n
    if excess <= 0:
        return
    counts['abundant'] += 1
    for p, a in fac.items():
        other_kernel = prod(t for t, b in fac.items() if t != p and b % 2)
        for q in factors(sigma_power(p, a)):
            if q == 2 or excess % q == 0:
                continue
            d = relative_order(p, q)
            if d == 1:
                continue
            assert (a + 1) % d == 0
            sign = -1 if ((q - 1) // d) % 2 else 1
            measured = pow((-2 * excess * other_kernel) % q, (q - 1) // 2, q)
            assert measured == sign % q, (n, p, a, d, q, excess)
            counts['order tests'] += 1
            examples.setdefault(d, (n, p, a, other_kernel, excess, q))
        if (a % 2 and other_kernel == 1 and excess % 2 == 0):
            s = isqrt(excess // 2)
            if excess == 2 * s * s and s % 2 and gcd(s, n) == 1:
                assert p % 8 in (1, 7)
                if p % 16 != 15:
                    assert (a + 1) % 4 == 0
                counts['positive single-odd-exponent E=2s² controls'] += 1


def check_conductors():
    checked = 0
    for e in range(1, 16):
        for r in [1, 3, 5, 7, 15]:
            for d in range(2, 21):
                eclass = -2 * e * r
                bound = lcm(2 * d, conductor(eclass))
                mismatches, units = 0, 0
                for h in range(1, bound + 1, d):
                    if gcd(h, bound) == 1:
                        units += 1
                        sign = -1 if ((h - 1) // d) % 2 else 1
                        mismatches += int(kronecker_symbol(kernel(eclass), h)) != sign if h % 2 else False
                v2 = (d & -d).bit_length() - 1
                classes = [eclass, -eclass, eclass * 2]
                exception = v2 <= 2 and d % conductor(classes[v2]) == 0
                assert (mismatches == 0) == exception, (e, r, d)
                assert mismatches == 0 or 2 * mismatches == units
                checked += 1
    return checked


if __name__ == '__main__':
    counts, examples = Counter(), {}
    for n in range(3, 180_001, 2):
        check_integer(n, counts, examples)
    # Give higher orders genuine abundant controls, even at large n.
    for p in primerange(11, 48):
        for a in range(2, 14):
            check_integer(945 * p ** a, counts, examples)
    print('Observed arithmetic', dict(sorted(counts.items())))
    print('First positive controls as (N, p, a, r, E, q) by order', sorted(examples.items()))
    print('Conductor-table tests', check_conductors())
