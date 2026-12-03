"""Independent successor-product search including prefixes near the deficiency boundary."""
import argparse
from bisect import bisect_left, bisect_right
from collections import Counter
from math import gcd, isqrt, prod

from check_successors import A, B, SECOND_LIMIT, candidate_products, prime, recover, sieve


def largest_needed_floor(h, g, b):
    # Require an upper bound on the final prime of at most 50 times the floor.
    # All the left-hand ratios (1+1/x)^2 (1+1/(50x)) decrease as x grows.
    def adequate(x):
        return h * (x + 1)**2 * (50 * x + 1) <= 50 * g * x**3
    if adequate(b):
        return b
    lo, hi = b, 2 * b
    while not adequate(hi):
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if adequate(mid):
            hi = mid
        else:
            lo = mid
    return hi


def pairs_from_successors(h, g, c, primes, counts):
    deficit = g - h
    d0 = max(c + 1, h // deficit + 1)
    dmax = (h * (2 * d0 + 1) - 1) // (deficit * d0)
    if dmax < d0:
        return
    emax = (h * (d0 + 1) - 1) // (deficit * d0 - h)
    low, high = (d0 + 1)**2 // 4 + 1, (dmax + 1) * (emax + 1) // 4
    first = low + (pow(4 * h, -1, g) - low) % g
    for v in range(first, high + 1, g):
        counts["successor_pairs"] += 1
        de, remainder = divmod(4 * h * v - 1, g)
        assert remainder == 0
        pair_sum = 4 * v - de - 1
        disc = pair_sum**2 - 4 * de
        if pair_sum <= 0 or disc <= 0:
            continue
        root = isqrt(disc)
        if root**2 != disc or (pair_sum - root) % 2:
            continue
        d, e = (pair_sum - root) // 2, (pair_sum + root) // 2
        if c < d < e and prime(d, primes) and prime(e, primes):
            yield d, e


def check_prefix(h, g, b, eligible, primes, small_prime_product, counts):
    floor = largest_needed_floor(h, g, b)
    if floor > b:
        if floor > eligible[-1]:
            raise ArithmeticError("third-prime table too short")
        counts["split_prefixes"] += 1
        for i in range(bisect_right(eligible, b), bisect_right(eligible, floor)):
            c = eligible[i]
            if h * (c + 1)**3 <= g * c**3:
                break
            hc, gc = h * (c + 1), g * c
            if gc <= hc or gcd(gc, hc) != 1:
                continue
            counts["third_prime_prefixes"] += 1
            for d, e in pairs_from_successors(hc, gc, c, primes, counts):
                yield c, d, e
    for u, v, cmax in candidate_products(h, g, floor):
        counts["successor_triples"] += 1
        if gcd(u, small_prime_product) == 1:
            yield from recover(u, v, floor, cmax, primes)


def self_check(primes):
    # This planted solution has its third prime in the separately enumerated interval.
    c, d, e = 11, 19, 47
    u, v = c*d*e, (c+1)*(d+1)*(e+1)
    h = pow(v, -1, u)
    g = (h*v - 1) // u
    counts = Counter()
    assert largest_needed_floor(h, g, 7) >= c
    assert (c, d, e) in list(check_prefix(h, g, 7, primes, primes, 1, counts))
    assert counts["split_prefixes"] == 1 and counts["successor_pairs"] > 0


def run(lower, upper):
    if not 400_000 <= lower < upper <= 528_308:
        raise ValueError("supported first-prime endpoints are 400000 through 528308")
    assert A * (lower + 1) * (SECOND_LIMIT + 1)**4 <= B * lower * SECOND_LIMIT**4
    assert B * lower**2 > A * (lower + 1)**2
    primes = sieve(1_000_000)
    self_check(primes)
    eligible = [q for q in primes if gcd(q + 1, B) == 1]
    small_prime_product = prod(primes[:200])
    assert primes[199] < lower
    counts = Counter()
    for i in range(bisect_left(eligible, lower), bisect_left(eligible, upper)):
        a = eligible[i]
        if A * (a + 1)**5 <= B * a**5:
            break
        counts["first_primes"] += 1
        ha, ga = A * (a + 1), B * a
        for j in range(i + 1, bisect_left(eligible, SECOND_LIMIT)):
            b = eligible[j]
            h, g = ha * (b + 1), ga * b
            if h * (b + 1)**3 <= g * b**3:
                break
            counts["prefix_pairs"] += 1
            if gcd(h, g) != 1:
                continue
            counts["coprime_pairs"] += 1
            for c, d, e in check_prefix(h, g, b, eligible, primes, small_prime_product, counts):
                assert a < b < c < d < e
                assert h * (c+1) * (d+1) * (e+1) - g * c*d*e == 1
                print("CANDIDATE", a, b, c, d, e, flush=True)
                counts["solutions"] += 1
    keys = ("first_primes", "prefix_pairs", "coprime_pairs", "successor_triples",
            "split_prefixes", "third_prime_prefixes", "successor_pairs", "solutions")
    print("range", lower, upper, *(f"{k}={counts[k]}" for k in keys), flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without Python optimization.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lower", type=int, help="inclusive")
    parser.add_argument("upper", type=int, help="exclusive")
    args = parser.parse_args()
    run(args.lower, args.upper)
