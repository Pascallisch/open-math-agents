"""Restrict the first two high primes in the eleven-factor excess-2310 families."""

from bisect import bisect_left
from collections import Counter
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import sys

directory = Path(__file__).resolve().parent
sys.path.insert(0, str(directory.parent / 'erdos470-coprime-to-six'))
from check_distinct_range import prime_list
from check_factor_bound import integer_pairs

EXCESS = 2310
SIZE = 10**28
PRIMES = prime_list(100000)


def possible(z, s, remaining, last, primes=PRIMES):
    """z is the known part of u and s is its divisor sum."""
    if gcd(z, s) != 1:
        return False
    m, sigma = 1155*z, 2304*s
    deficit = 2*m - sigma
    assert deficit > 0
    lower = max(last+1, sigma//deficit+1)
    index = bisect_left(primes, lower)
    minima = []
    while len(minima) < remaining:
        if index == len(primes):
            # Distinct odd primes are at least two apart, including beyond the sieve.
            minima = [lower+2*i for i in range(remaining)]
            break
        p = primes[index]
        index += 1
        if gcd(z, p+1) == 1:
            minima.append(p)
    k, j = prod(minima[:-1]), prod(p+1 for p in minima[:-1])
    if sigma*j*(minima[-1]+1) <= 2*m*k*minima[-1]:
        return False
    h = 2*m*k - sigma*j
    if h <= 0:
        return True
    high = k*(sigma*j-EXCESS)//h
    low = max(k*minima[-1], (SIZE+m-1)//m)
    b = 384*s*2**remaining
    modulus = lcm(294912, b//gcd(b, 385))
    assert gcd(z, modulus) == 1
    residue = -pow(z, -1, modulus)
    return low + (residue-low) % modulus <= high


def next_primes(z, s, remaining, last, primes=PRIMES):
    m, sigma = 1155*z, 2304*s
    deficit = 2*m - sigma
    assert deficit > 0 and remaining >= 3
    low = max(last+1, sigma//deficit+1)
    left, right = low, 2*remaining*m//deficit+1
    assert sigma*(right+1)**remaining <= 2*m*right**remaining
    while left < right:
        mid = (left+right)//2
        if sigma*(mid+1)**remaining > 2*m*mid**remaining:
            left = mid+1
        else:
            right = mid
    assert left <= primes[-1]
    for i in range(bisect_left(primes, low), bisect_left(primes, left)):
        p = primes[i]
        if possible(z*p, s*(p+1), remaining-1, p, primes):
            yield p


def exclude(z, s, remaining, last, counts, primes=PRIMES):
    counts[remaining] += 1
    if remaining == 2:
        m, sigma = 1155*z, 2304*s
        deficit = 2*m - sigma
        assert deficit > 0 and EXCESS % gcd(deficit, sigma) == 0
        low = max(last+1, sigma//deficit+1)
        high = (sigma+isqrt(sigma*(sigma+deficit)-deficit*EXCESS))//deficit
        if low <= high:
            for p, q in integer_pairs(sigma, deficit, low, high, EXCESS):
                assert m*p*q < SIZE, (z, p, q)
        return
    for p in next_primes(z, s, remaining, last, primes):
        exclude(z*p, s*(p+1), remaining-1, p, counts, primes)


def verify(show_pairs=False):
    if not __debug__:
        raise RuntimeError('Enable assertions')
    for low, threshold, expected_pairs in (
            ((1153,), 2600, 2728), ((1163,), 2600, 2661), ((1153, 1163), 3400, 47209)):
        z, s = prod(low), prod(p+1 for p in low)
        remaining = 7-len(low)
        rows = {}
        counts = Counter()
        for q in next_primes(z, s, remaining, EXCESS):
            if q >= threshold:
                exclude(z*q, s*(q+1), remaining-1, q, counts)
            else:
                seconds = list(next_primes(z*q, s*(q+1), remaining-1, q))
                if seconds:
                    rows[q] = seconds
        assert sum(map(len, rows.values())) == expected_pairs
        print('Low primes', low, 'remaining first primes', len(rows), min(rows), max(rows),
              'second-prime range', min(map(min, rows.values())), max(map(max, rows.values())),
              'ordered pairs', sum(map(len, rows.values())), 'upper-band nodes', dict(sorted(counts.items())), flush=True)
        assert list(rows) == [p for p in PRIMES if EXCESS < p < threshold]
        if show_pairs:
            for q, seconds in rows.items():
                print(q, *seconds)


if __name__ == '__main__':
    verify('--list-pairs' in sys.argv[1:])
