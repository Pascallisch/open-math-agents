"""Verify the upper part of the (47,211) mixed frontier by sieving T=t^2 u."""

from collections import Counter
from itertools import compress
from math import gcd, isqrt, prod
import sys
from check_fifteen_25 import divisor_sum
from check_fifteen_25_suffix import primes_between

SEED = (5, 7, 11, 13, 13, 17, 19, 23, 29)
START = 1_300_000
SPLITS = (START, 1_500_000, 1_750_000, 1_900_000, 2_020_000)


def allowed_table(p):
    result = [0] * p
    for t in range(1, p):
        inverse = pow(t * t, -1, p)
        for T in range(1, p):
            H = (t**4 + t**3 + T * (t + 1)) * inverse % p
            result[T] |= 1 << H
    return result


TABLES = [
    (p, allowed_table(p)) for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
]


def check_product(T, H, low, counts):
    for p, table in TABLES:
        if not (table[T % p] >> (H % p)) & 1:
            return
    counts["quartics"] += 1
    upper = isqrt(T // low)
    if upper < low:
        return

    def sign(t):
        return t**4 + t**3 - H * t * t + T * (t + 1)

    # The underlying real function is t^2+t+T/t+T/t^2.
    # Its second derivative 2+2T/t^3+6T/t^4 is positive.
    # This is its consecutive difference multiplied by t^2(t+1)^2.
    def increasing(t):
        return 2 * t * t * (t + 1) ** 3 >= T * (t * t + 3 * t + 1)

    def search(l, h, test):
        while l < h:
            mid = (l + h) // 2
            if test(mid):
                h = mid
            else:
                l = mid + 1
        return l

    trough = search(low, upper, increasing)
    # Two adjacent integers may in general tie for a discrete convex minimum.
    for t in (
        search(low, trough, lambda x: sign(x) <= 0),
        search(trough, upper, lambda x: sign(x) >= 0),
        min(upper, trough + 1),
    ):
        if sign(t) == 0:
            u, r = divmod(T, t * t)
            assert r or u < low or u == t, (T, t, u)


def candidate_indices(firstT, firstH, z, D, length):
    if length < 50:
        return range(length)
    allowed = bytearray([1]) * length
    for p, table in TABLES[:10]:
        for k in range(min(length, p)):
            T = (firstT + k * z) % p
            H = (firstH + k * D) % p
            if not (table[T] >> H) & 1:
                allowed[k::p] = bytes(1 + (length - k - 1) // p)
    return compress(range(length), allowed)


def main(start, stop):
    factors = SEED + (47, 211)
    m, s = prod(factors), divisor_sum(factors)
    d = 2 * m - s
    assert gcd(2 * m, s) == 10 and d > 0
    counts = Counter()
    for p in primes_between(start, min(stop, 1 + 6 * m // d)):
        M = m * p
        S = s * (p + 1)
        if gcd(2 * M, S) != 10:
            continue
        a = M // 5
        z = S // 10
        D = a - z
        assert D > 0
        lower = max(p, z // D) + 1
        upper = 2 * a // D
        if lower > upper:
            continue

        # Select a cutoff approximately minimizing the direct and product scans.
        # The cutoff only controls which of two exhaustive checks covers each prime.
        def cost(cut):
            if cut > upper:
                return cut - lower
            den = D * cut - a
            if den <= 0:
                return 10**80
            r = (a * (cut - 1) - 1) // den
            return cut - lower + max(0, (upper * r * r - cut**3) // z) // 16

        lo, hi = lower, upper + 1
        while hi - lo > 8:
            off = (hi - lo) // 3
            if cost(lo + off) < cost(hi - off):
                hi -= off
            else:
                lo += off
        cut = lower if p >= SPLITS[-1] else min(range(lo, hi + 1), key=cost)
        for prime in primes_between(lower, cut - 1):
            w = z * (prime + 1)
            first_deficit = D * prime - z
            w2 = w * prime + z
            d2 = first_deficit * prime - z
            if d2 > 0:
                q, rem = divmod(w2 - 1, d2)
                assert rem or q <= prime
            q = w // first_deficit + 1
            assert q <= prime or (first_deficit * q - w) * q != w - 1
            counts["direct_primes"] += 1
        counts["prefixes"] += 1
        if cut > upper:
            continue
        lower = cut
        assert D * lower > a
        # For two distinct prime powers of primes b<c and b>=lower,
        # z*b/(b-1)*c/(c-1)>a, hence c<a*(b-1)/(D*b-a).
        # The rational upper bound decreases as b increases.
        bigger_max = (a * (lower - 1) - 1) // (D * lower - a)
        T_min = lower**3
        T_max = upper * bigger_max**2
        residue = -pow(a, -1, z) % z
        first = T_min + (residue - T_min) % z
        length = max(0, 1 + (T_max - first) // z)
        H0, r = divmod(D * first + 1, z)
        assert not r
        counts["products"] += length
        for index in candidate_indices(first, H0 - 1, z, D, length):
            check_product(first + index * z, H0 - 1 + index * D, lower, counts)
    print(start, stop, dict(counts), flush=True)
    return counts


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    if len(sys.argv) == 3:
        main(int(sys.argv[1]), int(sys.argv[2]))
    else:
        f = SEED + (47, 211)
        m, s = prod(f), divisor_sum(f)
        # Three distinct new prime powers have abundancy less than p/(p-3).
        maximum = 1 + 6 * m // (2 * m - s)
        totals = Counter()
        for low, next_low in zip(SPLITS, SPLITS[1:] + (maximum + 1,)):
            totals.update(main(low, next_low - 1))
        print("Total", dict(totals), flush=True)
