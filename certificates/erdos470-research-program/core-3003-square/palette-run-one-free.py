"""Every consecutive prime run and one additional bare prime in the stationary palette."""

from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction
from itertools import accumulate
from math import gcd, isqrt, prod

from sympy import factorint, legendre_symbol


V = 3003**2
Y = 2 * (V - 832)
X, K = 22022, 22021
SCALE = 10**45
MIN_RANK, MAX_RANK = 410, 818


def primes_through(high):
    flags = bytearray(b"\x01") * (high + 1)
    flags[:2] = b"\x00\x00"
    for p in range(2, isqrt(high) + 1):
        if flags[p]:
            count = (high - p * p) // p + 1
            flags[p * p :: p] = bytes(count)
    return [n for n in range(V + 1, high + 1) if flags[n]]


def log_weight(base, terms):
    """Lower integer bound for SCALE * -log(1-1/base); error <terms+1."""
    power = base
    weight = 0
    for j in range(1, terms + 1):
        weight += SCALE // (j * power)
        power *= base
    assert SCALE < (terms + 1) * (power - power // base)
    return weight


def cube_ranges(primes, defect, eligible):
    """For each cube count, compare the exact min and max possible reciprocal masses."""
    lo_error = Fraction(MAX_RANK * (MAX_RANK - 1), 2 * V**6) + Fraction(1, K * V**6)
    hi_error = Fraction(MAX_RANK, V**5)
    low, high = defect - hi_error, defect + lo_error
    values = [Fraction(1, p**3) for p in primes if p in eligible]
    # The window is closed outward so the screen remains necessary.
    lows = [Fraction(), *accumulate(reversed(values))]
    highs = [Fraction(), *accumulate(values)]
    return [n for n in range(len(lows)) if lows[n] <= high and low <= highs[n]]


def eligible_cubic(p):
    n = p * p + p + 1
    if n % 3 == 0:
        return False
    factors = factorint(n)
    assert prod(int(point) ** e for point, e in factors.items()) == n
    return all(X % point and legendre_symbol(182, point) == 1 for point in factors)


def candidates(inverse, window, length, log_x, log_error, max_tail):
    low = log_x - window - 7 * length
    high = log_x - window + log_error
    return range(bisect_left(inverse, -high - max_tail),
                 bisect_right(inverse, -low + 7))


def ratio_log(x, k):
    """For planted rational levels, outward bound for SCALE * log(x/k)."""
    a = SCALE * (x - k) // x
    assert 0 < a + 1 < SCALE // 10_000
    weight = sum(a**j // (j * SCALE**(j - 1)) for j in range(1, 11))
    # Initial replacement costs <2 units by the derivative of -log(1-z).
    # Ten signed truncations cost <10, and the remaining series costs <1.
    return weight, 13


def plant_level(support):
    # Try two deterministic square patterns if the Euler numerator shares a base.
    for shift in range(30):
        exponents = [2 if (j + shift) % 5 < 2 else 4 for j in range(len(support))]
        powers = [p**e for p, e in zip(support, exponents)]
        value = prod(powers)
        sigma = prod((p * power - 1) // (p - 1) for p, power in zip(support, powers))
        if gcd(value, sigma) == 1:
            break
    else:
        raise AssertionError("no planted coprime Euler product")
    k = -pow(sigma, -1, value) % value
    x = (k * sigma + 1) // value
    while gcd(x * k, value) != 1:
        x, k = x + sigma, k + value
    assert x * value - k * sigma == 1 and gcd(x, k) == 1 and k > K
    return x, k, exponents.count(2)


def plant(primes, weights, inverse, start, length, index, max_tail):
    support = sorted([*primes[start:start + length], primes[index]])
    x, k, count = plant_level(support)
    log_x, error = ratio_log(x, k)
    window = sum(weights[start:start + length])
    result = candidates(inverse, window, length, log_x, error, max_tail)
    assert list(result) == [index]
    radical = prod(support)
    totient = prod(p - 1 for p in support)
    defect = 1 - Fraction(x * totient, k * radical)
    # k>K makes the original absolute error limits conservative for this plant.
    possibilities = cube_ranges(support, defect, set(support))
    assert 0 < defect < Fraction(MAX_RANK, V**3) and count in possibilities
    print("planted exact return", primes[start], primes[start + length - 1], length,
          "recovered outside prime", primes[index], "actual squared count", count,
          "permitted", possibilities)


def main():
    primes = primes_through(Y)
    n = len(primes)
    weights = [log_weight(p, 6) for p in primes]
    inverse = [-w for w in weights]
    assert all(left < right for left, right in zip(inverse, inverse[1:]))
    prefix = [0, *accumulate(weights)]
    log_x = log_weight(X, 10)
    max_tail = (2 * SCALE * MAX_RANK + V**3 - 1) // V**3
    small_n, large_n = MIN_RANK - 1, MAX_RANK - 1
    min_w = log_x - 7 * large_n - weights[0] - 7
    max_w = log_x + 11 - weights[-1] + max_tail
    total = sum(n - length + 1 for length in range(small_n, large_n + 1))
    stats = Counter()
    cards = []
    support_ids = set()
    for start in range(n - small_n + 1):
        first = start + small_n
        stop = min(start + large_n, n) + 1
        left = bisect_left(prefix, prefix[start] + min_w, first, stop)
        right = bisect_right(prefix, prefix[start] + max_w, left, stop)
        for end in range(left, right):
            stats["window enclosures"] += 1
            length = end - start
            window = prefix[end] - prefix[start]
            for index in candidates(inverse, window, length, log_x, 11, max_tail):
                stats["all log hits"] += 1
                if start <= index < end:
                    stats["not fresh"] += 1
                    continue
                stats["fresh log hits"] += 1
                bare = sorted([*primes[start:end], primes[index]])
                support_ids.add(tuple(bare))
                radical = prod(bare)
                totient = prod(p - 1 for p in bare)
                defect = 1 - Fraction(X * totient, K * radical)
                record = [primes[start], primes[end - 1], length, primes[index]]
                if not 0 < defect < Fraction(MAX_RANK, V**3):
                    scaled = (defect * V**3 * 10**9) // MAX_RANK
                    cards.append((record, "global defect fails; floor(1e9*D/dmax)", scaled))
                    continue
                stats["global defect passes"] += 1
                all_counts = cube_ranges(bare, defect, set(bare))
                if not all_counts:
                    cards.append((record, "all-prime cubic count fails"))
                    continue
                stats["all-prime count passes"] += 1
                mod3 = {p for p in bare if p % 3 == 2}
                mod3_counts = cube_ranges(bare, defect, mod3)
                if not mod3_counts:
                    cards.append((record, "mod-3 cubic count fails", all_counts))
                    continue
                stats["mod-3 count passes"] += 1
                split = {p for p in mod3 if eligible_cubic(p)}
                split_counts = cube_ranges(bare, defect, split)
                if split_counts:
                    stats["all-factor count passes"] += 1
                cards.append((record, "all-factor cubic count", all_counts, mod3_counts,
                              len(split), split_counts))
    print("full primes", n, "endpoints", primes[0], primes[-1])
    print("inclusive run lengths", small_n, large_n, "consecutive runs", total)
    print("run/fresh-prime placements before filters",
          sum((n - k + 1) * (n - k) for k in range(small_n, large_n + 1)))
    print("unique bare supports in fresh log screen", len(support_ids))
    print("counters", sorted(stats.items()))
    for card in cards:
        print("card", *card)
    plant(primes, weights, inverse, 0, small_n, n - 1, max_tail)
    plant(primes, weights, inverse, n - large_n, large_n, 0, max_tail)


if __name__ == "__main__":
    main()
