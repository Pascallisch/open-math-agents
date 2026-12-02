"""Replay the minimum-seven result by choosing a complete prime power at once.

Run python3 check_seven_blocks.py with assertions enabled. This reuses the
published prefix and terminal certificates, with a different enumeration
and an upper bound obtained from the smallest prime powers.
"""

from collections import Counter
from functools import lru_cache
from math import prod

from check_factor_bound import (certify_range, covered_by_fang, covers_new_tail,
                               distinct_or_square, next_prime, profile, small_holes)


@lru_cache(16384)
def prime_power_bound(first, remaining):
    primes = [first]
    while len(primes) < remaining:
        primes.append(next_prime(primes[-1]))
    cutoff = primes[-1]
    powers = []
    for p in primes:
        power = p
        while power <= cutoff:
            powers.append(power)
            power *= p
    smallest = sorted(powers)[:remaining]
    return prod(v + 1 for v in smallest), prod(smallest)


def visit_blocks(factors, m, sigma, remaining, counts, first_prime=None,
                 abundancy_bound=prime_power_bound):
    assert sigma < 2 * m
    p = first_prime if first_prime is not None else (next_prime(factors[-1]) if factors else 7)
    if remaining == 1:
        deficit = 2 * m - sigma
        q_max = (sigma - 1) // deficit
        if q_max >= p:
            certify_range(factors, m, sigma, None, q_max, m * q_max,
                          sigma - deficit * p, counts)
        return
    if factors and covers_new_tail(factors, m, sigma, remaining):
        counts["prefix_certificates"] += 1
        return
    if remaining == 2:
        numerator, denominator = abundancy_bound(p, remaining)
        if sigma * numerator > 2 * m * denominator:
            distinct_or_square(factors, m, sigma, counts)
        return

    numerator, denominator = abundancy_bound(p, remaining)
    while sigma * numerator > 2 * m * denominator:
        next_p = next_prime(p)
        power = sum_of_powers = 1
        for exponent in range(1, remaining + 1):
            power *= p
            sum_of_powers += power
            new_m, new_sigma = m * power, sigma * sum_of_powers
            tail = remaining - exponent
            if tail == 0:
                excess = new_sigma - 2 * new_m
                if excess > 0 and not covered_by_fang(new_m, excess):
                    full = factors + (p,) * exponent
                    margin, _ = profile(full)
                    assert excess <= new_sigma - new_m - margin
                    assert excess >= margin or excess not in small_holes(full[:7], margin)
            elif new_sigma >= 2 * new_m:
                # Every larger exponent would leave a nondeficient proper divisor.
                break
            else:
                upper_num, upper_den = abundancy_bound(next_p, tail)
                if new_sigma * upper_num > 2 * new_m * upper_den:
                    visit_blocks(factors + (p,) * exponent, new_m, new_sigma, tail, counts,
                                 abundancy_bound=abundancy_bound)
        p = next_p
        numerator, denominator = abundancy_bound(p, remaining)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert 8**2 < 2 * 7**2
    for k in range(3, 25):
        counts = Counter()
        visit_blocks((), 1, 1, k, counts)
        print(k, dict(counts), flush=True)
