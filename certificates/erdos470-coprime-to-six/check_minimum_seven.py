"""Check weird numbers coprime to 30, with prime factors counted with multiplicity.

Run python3 check_minimum_seven.py with assertions enabled. The derivation
and an independent prime-power enumeration are described in minimum-seven.md.
"""

from collections import Counter
from functools import lru_cache
from math import prod

from check_factor_bound import (adjoin, certify_range, covered_by_fang,
                               covers_new_tail, distinct_or_square, next_prime,
                               profile, small_holes)


@lru_cache(32768)
def largest_abundancy(first, remaining):
    """Maximum sigma(u)/u with exactly remaining factors, each >= first."""
    primes = [first]
    while len(primes) < remaining:
        primes.append(next_prime(primes[-1]))
    largest = primes[-1]
    denominators = primes.copy()
    for p in primes:
        d = p * (p + 1)
        while d <= largest:
            denominators.append(d)
            d = p * (d + 1)
    chosen = sorted(denominators)[:remaining]
    return prod(d + 1 for d in chosen), prod(chosen)


def visit(factors, value, sigma, remaining, counts, *, omit_seven=False):
    assert sigma < 2 * value
    if factors:
        last = factors[-1]
        if sigma * (last + 1)**remaining <= 2 * value * last**remaining:
            return
        # Repetition of last is handled on its own, before applying any
        # bound or certificate depending on a tail coprime to the prefix.
        new_value = value * last
        new_sigma = adjoin(factors, sigma, last)
        if remaining > 1 and new_sigma < 2 * new_value:
            visit(factors + (last,), new_value, new_sigma, remaining - 1, counts,
                      omit_seven=omit_seven)
        elif remaining == 1 and new_sigma > 2 * new_value:
            excess = new_sigma - 2 * new_value
            if not covered_by_fang(new_value, excess):
                full = factors + (last,)
                margin, _ = profile(full)
                assert excess <= new_sigma - new_value - margin
                assert excess >= margin or excess not in small_holes(full[:7], margin)

        p = 11 if omit_seven and last == 5 else next_prime(last)
        if remaining == 1:
            deficit = 2 * value - sigma
            q_max = (sigma - 1) // deficit
            if q_max >= p:
                certify_range(factors, value, sigma, None, q_max, value * q_max,
                              sigma - deficit * p, counts)
            return
    else:
        p = 5 if omit_seven else 7

    numerator, denominator = largest_abundancy(p, remaining)
    if sigma * numerator <= 2 * value * denominator:
        return
    if factors and covers_new_tail(factors, value, sigma, remaining):
        counts["prefix_certificates"] += 1
        return
    if remaining == 2:
        distinct_or_square(factors, value, sigma, counts)
        return
    while sigma * numerator > 2 * value * denominator:
        counts["new_prime_choices"] += 1
        new_value = value * p
        new_sigma = sigma * (p + 1)
        if new_sigma < 2 * new_value:
            visit(factors + (p,), new_value, new_sigma, remaining - 1, counts,
                  omit_seven=omit_seven)
        p = 11 if omit_seven and p == 5 else next_prime(p)
        numerator, denominator = largest_abundancy(p, remaining)


def verify(maximum):
    if not __debug__:
        raise RuntimeError('Enable assertions')
    assert 8**2 < 2 * 7**2
    for k in range(3, maximum + 1):
        counts = Counter()
        visit((), 1, 1, k, counts)
        print(k, dict(counts), flush=True)


if __name__ == '__main__':
    verify(24)
