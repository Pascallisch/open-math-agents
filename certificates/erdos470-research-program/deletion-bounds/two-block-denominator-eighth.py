"""Exact controls for two prime powers crossing a deficient rational threshold."""

from collections import Counter
from math import gcd

from sympy import isprime, primerange


def sigma_power(p, power):
    return (p * power - 1) // (p - 1)


def margins(x, numerator, p, first, q, second):
    def margin(left, right):
        return (
            numerator * sigma_power(p, left) * sigma_power(q, right)
            - 2 * x * left * right
        )

    return margin(first, second), margin(first // p, second), margin(first, second // q)


def verify(x, numerator, p, first, q, second):
    deficiency = 2 * x - numerator
    lam = deficiency * p - 2 * x
    saturation = 2 * x * (p - 1) - lam * q
    assert gcd(2 * x, p * q) == 1
    assert 1 <= saturation and lam != 0 and p * deficiency < 4 * x and q < 4 * x**2
    assert second < 2 * x * q * first and first < 2 * x * p * second
    assert saturation * first * second < numerator * (p * first + p * q * second)
    assert saturation * first * second < numerator * (p * q * first + q * second)
    assert first * second < (64 * x) ** 8
    if lam < 0:
        assert -lam * first < numerator
    if lam > 0 and first == p**3 and second == q**3:
        upper_head = deficiency**2 * first - numerator * lam * q
        numeric_gap = saturation * first - numerator * q
        assert 0 < numeric_gap * q**2 < numerator * p**4
        assert upper_head == (
            deficiency * (deficiency + lam) * p**2
            + numerator * ((deficiency + lam) * p - lam + saturation)
        )
        assert upper_head - lam * numeric_gap == (deficiency**2 - lam * saturation) * first
    if second < 2 * numerator * p:
        return "small Q"
    if first >= 2 * numerator * q:
        return "both large"
    return "small P only"


def small_boxes():
    branches = Counter()
    cube_count = 0
    for p in primerange(3, 35):
        for q in primerange(p + 1, 90):
            for a in range(1, 6):
                first = p**a
                for b in range(1, 6):
                    second = q**b
                    full_sigma = sigma_power(p, first) * sigma_power(q, second)
                    drop_p = sigma_power(p, first // p) * sigma_power(q, second)
                    drop_q = sigma_power(p, first) * sigma_power(q, second // q)
                    for x in range(1, 110, 2):
                        if gcd(2 * x, p * q) > 1:
                            continue
                        least = 2 * x * first * second // full_sigma + 1
                        most = min(
                            (2 * x * (first // p) * second - 1) // drop_p,
                            (2 * x * first * (second // q) - 1) // drop_q,
                            2 * x - 1,
                        )
                        for numerator in range(least, most + 1):
                            if gcd(x, numerator) == 1:
                                signs = margins(x, numerator, p, first, q, second)
                                assert signs[0] > 0 > max(signs[1:])
                                branches[verify(x, numerator, p, first, q, second)] += 1
                                cube_count += a == b == 3
    print("finite rational crossings", sum(branches.values()))
    print("first reduction", sorted(branches.items()))
    print("cubical crossings", cube_count)


def prime_controls():
    for lower in [10, 100, 1000, 10_000, 100_000, 1_000_000]:
        for p in range(lower + (5 - lower) % 12, lower + 5000, 12):
            x = (5 * p - 3) // 2
            numerator = 2 * x - 5
            q, remainder = divmod(2 * x * (p - 1) - 1, 3)
            assert remainder == 0
            if not isprime(p) or not isprime(q):
                continue
            first, second = p**4, q**2
            full, left, right = margins(x, numerator, p, first, q, second)
            assert full > 0 > max(left, right) and gcd(numerator, x) == 1
            branch = verify(x, numerator, p, first, q, second)
            print("scale control", (p, q), "A/X", (numerator, x), "branch", branch)
            break
        else:
            raise AssertionError("no rational control in the documented range")


if __name__ == "__main__":
    small_boxes()
    prime_controls()
