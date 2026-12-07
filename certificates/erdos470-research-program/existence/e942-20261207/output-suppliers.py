"""A rigorous upper Euler mass for all complete blocks producing only 2 and 79."""

from fractions import Fraction as F
from math import isqrt, prod


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def root(n, degree):
    low, high = 0, 1 << ((n.bit_length() + degree - 1) // degree)
    while low + 1 < high:
        mid = (low + high) // 2
        if mid**degree <= n:
            low = mid
        else:
            high = mid
    assert low**degree <= n < (low + 1)**degree
    return low


def possible(p):
    # The finite large entries may be composite; inclusion overestimates the sum.
    return (p == 631 or p > 942) and (p > 10**10 or prime(p))


def saturated(bases):
    return prod(F(p, p - 1) for p in bases)


def last_cap(target, others):
    cut = target / (target - others)
    return -(-cut.numerator // cut.denominator) - 1


if __name__ == "__main__":
    ell = 79
    bases = set()
    for a in range(1, 33):
        for b in range(7):
            p = 2**a * ell**b - 1
            if possible(p):
                bases.add(p)
    for height in (2, 12):
        for k in range(1, 6 * height + 1):
            output = ell**k
            p = root(output, height)
            assert not (possible(p) and (p**(height + 1) - 1) // (p - 1) == output)
    odd_tail = F(2, 2**32) * F(79, 78) + F(2, 78 * 79**6)
    even_tail = F(2 * (2 + 12), 79**6) * F(79, 78)
    full_mass = sum(F(1, p) for p in bases) + odd_tail + even_tail
    print("finite mass superset and guaranteed first bases", len(bases), sorted(bases)[:7])
    print("full mass < 1837/10^6", full_mass < F(1837, 10**6))
    assert {631, 8191, 10111} <= bases
    assert full_mass < F(1837, 10**6)
    assert full_mass - F(1, 631) < F(253, 10**6)
    target = F(8295, 8242)
    generic = [p for p in range(943, 994) if prime(p)]
    assert generic[:6] == [947, 953, 967, 971, 977, 983]

    # Each partition is exhaustive and avoids counting 631 twice.
    if_631_smooth = saturated(generic[:4]) / (1 - F(1837, 10**6))
    if_631_absent = saturated(generic[:5]) / (1 - F(253, 10**6))
    if_631_nonsmooth = saturated([631] + generic[:4]) / (1 - F(253, 10**6))
    assert max(if_631_smooth, if_631_absent, if_631_nonsmooth) < target
    caps = [last_cap(target, v) for v in (if_631_smooth, if_631_absent, if_631_nonsmooth)]
    assert caps == [2502, 1040, 2504]
    print("minimum nonsmooth block counts and corresponding largest-base caps",
          list(zip(("631 singleton", "631 absent", "631 higher"), (5, 6, 6), caps)))
    for necessary in (8191, 10111):
        remaining_mass = F(253, 10**6) - F(1, necessary)
        assert saturated(generic[:6]) / (1 - remaining_mass) < target
    print("no-631 minimum case forces singleton blocks", 8191, 10111)

    # If only powers of two are considered smooth, all their bases are
    # Mersenne primes of odd prime exponent at least 13.
    assert 2**11 - 1 == 23 * 89
    pure_two = F(6144, 6143)
    assert pure_two * saturated([631] + generic[:4]) < target
    assert pure_two * saturated(generic[:6]) < target
    print("minimum blocks supplying any odd output prime, with/without 631", 6, 7)
