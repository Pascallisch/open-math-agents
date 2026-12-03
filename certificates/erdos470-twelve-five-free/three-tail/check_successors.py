"""Independently test five ordered primes by reconstructing the last three."""
import argparse
from bisect import bisect_left, bisect_right
from collections import Counter
from math import gcd, isqrt, prod


A, B = 16_588_800, 16_588_957
SECOND_LIMIT = 600_000


def sieve(limit):
    keep = bytearray([1]) * (limit + 1)
    keep[:2] = bytes(2)
    for i in range(2, isqrt(limit) + 1):
        if keep[i]:
            keep[i * i::i] = bytes((limit - i * i) // i + 1)
    return [i for i, flag in enumerate(keep) if flag]


def prime(value, primes):
    if value < 2:
        return False
    for p in primes:
        if p * p > value:
            return True
        if value % p == 0:
            return False
    raise ArithmeticError("primality trial division exhausted")


def candidate_products(h, g, b):
    """Yield (cde, (c+1)(d+1)(e+1)) by the successor product modulo g."""
    den_d = g * b - h * (b + 1)
    den_e = g * b**2 - h * (b + 1)**2
    if not (g > h and den_d > 0 and den_e > 0):
        raise ArithmeticError("this prefix needs a different tail bound")
    cmax = (h * (3 * b**2 + 3 * b + 1) - 1) // ((g - h) * b**2)
    dmax = (h * (b + 1) * (2 * b + 1) - 1) // (den_d * b)
    emax = (h * (b + 1)**2 - 1) // den_e
    lower = (b + 1)**3 // 8 + 1
    upper = (cmax + 1) * (dmax + 1) * (emax + 1) // 8
    # Eight divides the product of the three even successors.
    inverse = pow(8 * h, -1, g)
    first = lower + (inverse - lower) % g
    for y in range(first, upper + 1, g):
        product, remainder = divmod(8 * h * y - 1, g)
        assert remainder == 0
        if b**3 < product <= cmax * dmax * emax:
            yield product, 8 * y, cmax


def recover(product, successors, b, cmax, primes):
    # cd+ce+de >= 3(cde)^(2/3) by AM-GM.
    if (successors - product - 1)**3 < 27 * product**2:
        return
    if cmax > primes[-1]:
        raise ArithmeticError("third-prime table does not reach its bound")
    for i in range(bisect_right(primes, b), bisect_right(primes, cmax)):
        c = primes[i]
        if c**3 >= product:
            break
        if product % c or successors % (c + 1):
            continue
        de = product // c
        pair_sum = successors // (c + 1) - de - 1
        discriminant = pair_sum**2 - 4 * de
        if discriminant <= 0 or pair_sum <= 0:
            continue
        root = isqrt(discriminant)
        if root**2 != discriminant or (pair_sum - root) % 2:
            continue
        d, e = (pair_sum - root) // 2, (pair_sum + root) // 2
        if c < d < e and prime(d, primes) and prime(e, primes):
            yield c, d, e


def self_check(primes):
    # Coefficients constructed from a known five-prime solution of difference one.
    a, b = 11, 13
    h, g = 490_537 * (a + 1) * (b + 1), 670_237 * a * b
    hits = [tail for u, v, cap in candidate_products(h, g, b)
            for tail in recover(u, v, b, cap, primes)]
    assert (17, 19, 23) in hits


def run(lower, upper):
    if not 423_000 <= lower < upper <= 528_308:
        raise ValueError("supported first-prime endpoints are 423000 through 528308")
    # Even the smallest a and four primes at SECOND_LIMIT would be deficient.
    assert A * (lower + 1) * (SECOND_LIMIT + 1)**4 <= B * lower * SECOND_LIMIT**4
    primes = sieve(1_000_000)
    self_check(primes)
    small_prime_product = prod(p for p in primes[:200] if p < lower)
    eligible = [p for p in primes if p < SECOND_LIMIT and gcd(p + 1, B) == 1]
    counts = Counter()
    for i in range(bisect_left(eligible, lower), bisect_left(eligible, upper)):
        a = eligible[i]
        if A * (a + 1)**5 <= B * a**5:
            break
        counts["first_primes"] += 1
        ha, ga = A * (a + 1), B * a
        for j in range(i + 1, len(eligible)):
            b = eligible[j]
            h, g = ha * (b + 1), ga * b
            if h * (b + 1)**3 <= g * b**3:
                break
            counts["prefix_pairs"] += 1
            if gcd(h, g) != 1:
                continue
            counts["coprime_pairs"] += 1
            for u, v, cmax in candidate_products(h, g, b):
                counts["tail_products"] += 1
                if gcd(u, small_prime_product) != 1:
                    continue
                for c, d, e in recover(u, v, b, cmax, primes):
                    assert h * (c+1) * (d+1) * (e+1) == g * c * d * e + 1
                    print("CANDIDATE", a, b, c, d, e, flush=True)
                    counts["solutions"] += 1
    keys = ("first_primes", "prefix_pairs", "coprime_pairs", "tail_products", "solutions")
    print("range", lower, upper, *(f"{k}={counts[k]}" for k in keys), flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without Python optimization.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lower", type=int, help="inclusive")
    parser.add_argument("upper", type=int, help="exclusive")
    args = parser.parse_args()
    run(args.lower, args.upper)
