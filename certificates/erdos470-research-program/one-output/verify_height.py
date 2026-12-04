"""Exact prime-sum certificate for an odd excess-two integer with one odd output."""
from array import array
from bisect import bisect_right
from fractions import Fraction
from itertools import accumulate
from math import isqrt, prod

HEIGHT = 75_000_000_000
SCALE = 10**14
LIMIT = 6_000_000


def primes_below(bound):
    flag = bytearray([1]) * (bound + 1)
    flag[:2] = bytes(2)
    for p in range(2, isqrt(bound) + 1):
        if flag[p]:
            flag[p * p::p] = bytes((bound - p * p) // p + 1)
    return flag, array("I", (n for n in range(3, bound + 1, 2) if flag[n]))


def reciprocal_caps(primes, floor, count):
    start = bisect_right(primes, floor)
    values = primes[start:start + count]
    assert len(values) == count
    rounded = ((SCALE + p - 2) // (p - 1) for p in values)
    return array("Q", accumulate(rounded, initial=0))


def normal_lengths(flag, primes):
    # Entry r is a lower bound for the largest length among r normal blocks.
    out = [1, 3]
    matched = set()
    for p in primes[bisect_right(primes, 50):]:
        mate = None
        for ratio in (3, 2):
            lower, remainder = divmod(p - 1, ratio)
            q = lower + 1
            if remainder == 0 and q > 50 and flag[q] and q not in matched:
                mate = q
                break
        if mate is None:
            out.append(p)
        else:
            assert p not in matched
            matched.update((mate, p))
        r = len(out) - 1
        if 5 * (out[-1] - 1) * r > HEIGHT:
            return out
    raise ValueError("insufficient prime range")


def base_index(t, extra, log_sum):
    x = Fraction(1, 1023) + Fraction(t, (t - 1) ** 2) + log_sum
    assert 0 < x < 1
    exp_bound = 1 + x + x * x / (2 * (1 - x / 3))
    return extra * Fraction(4 * 8 * 31 * 127, 3 * 7 * 30 * 126) * exp_bound


def small_fermat_cases(flag):
    possible = {(3, 13): (2, 2, 2, 3, 5, 7, 13, 73),
                (5, 11): (2, 3, 5, 11, 71, 521),
                (5, 13): (2, 2, 3, 3, 5, 7, 13, 31, 601)}
    divisors = {(3, 17): 1871, (3, 19): 1597, (3, 23): 47, (5, 17): 409}
    for q, limit in [(3, 29), (5, 19)]:
        for ell in range(3, limit, 2):
            if not flag[ell]:
                continue
            t = (q**ell - 1) // (q - 1)
            if t <= 320_000:
                continue
            if (q, ell) in divisors:
                d = divisors[q, ell]
                assert 1 < d < t and t % d == 0
                continue
            factors = possible[q, ell]
            assert prod(factors) == t - 1 and all(flag[f] for f in factors)
            assert t < 100_000**2
            # The previous spacing bound uses log(t^2/C)>20 at these t.
            assert 3**20 < Fraction(t**2 * 999999, 1000000)
            orders = sorted(set(f for f in factors if f >= 29))
            tail = sum((Fraction(1, 999999) + Fraction(f - 1, 20 * 999999)
                        for f in orders), Fraction(0))
            cap = base_index(t, Fraction(5, 4), tail)
            assert cap < Fraction(1987, 1000)
            print("small order", q, ell, t, orders, "index < 1.987")
        degree_bound = 3 * q**(limit - 2) // 10
        assert degree_bound > HEIGHT
        print("first remaining length", q, limit, "log10(M) >", degree_bound)


def main():
    flag, primes = primes_below(LIMIT)
    small_fermat_cases(flag)
    degrees = normal_lengths(flag, primes)
    r_end = len(degrees) - 1
    normal = reciprocal_caps(primes, 100_000, r_end)
    exotic = reciprocal_caps(primes, 1_000_000, isqrt(HEIGHT))
    maximum = (-1, 0, 0)
    for r, degree in enumerate(degrees):
        k = isqrt(HEIGHT)
        if r:
            k = min(k, (HEIGHT // (5 * (degree - 1)) - r) // 3)
        if k < 0:
            assert r == r_end
            break
        maximum = max(maximum, (normal[r] + exotic[k], r, k))
    rounded, r, k = maximum
    assert Fraction(rounded, SCALE) < Fraction(134, 1000)
    assert base_index(320_000, Fraction(11, 10), Fraction(134, 1000)) < 2
    print("upper log sum / scale, R, K", maximum, SCALE)
    print("normal count at first impossible row", r_end)
    print("uniform lower bound on decimal digits", HEIGHT + 1)


if __name__ == "__main__":
    main()
