"""Restrict excess 2310 in an eleven-factor odd weird number divisible by 1155."""

from bisect import bisect_left, bisect_right
from collections import Counter
from math import gcd, prod
from pathlib import Path
import sys

certificate_dir = Path(__file__).resolve().parent
sys.path.insert(0, str(certificate_dir))
sys.path.insert(0, str(certificate_dir.parent / "erdos470-coprime-to-six"))
from check_distinct_range import prime_list
from check_eleven_five_square import check_pair
from check_nine_blocks import nextprime

CORE = 1155
SIGMA = 2304
EXCESS = 2310
LIMIT = 10**28
LOW = (1153, 1163)


def small_divisor_check():
    ds = [1]
    for p in (3, 5, 7, 11):
        ds += [p*d for d in ds]
    assert sorted(ds)[-1] == CORE and sum(ds) == SIGMA
    bits = 1
    for d in ds:
        bits |= bits << d
    missing = [e for e in range(SIGMA + 1) if not (bits >> e) & 1]
    assert missing == [2, 1147, 1150, 1151, 1152, 1153, 1154, 1157, 2302]
    assert nextprime(SIGMA // (2*CORE - SIGMA)) == 389
    retained = [p for p in prime_list(EXCESS) if p >= 389 and not (bits >> (EXCESS - p)) & 1]
    assert retained == list(LOW)
    # Both retained low primes may occur together. Other divisors not in ds
    # are larger than EXCESS unless they equal one of these two primes.
    for p in LOW:
        bits |= bits << p
    assert not (bits >> EXCESS) & 1


def prefix(a, b):
    m = CORE * LOW[0]**a * LOW[1]**b
    sigma = SIGMA * prod(sum(p**j for j in range(e+1)) for p, e in zip(LOW, (a, b)))
    assert sigma < 2*m
    return m, sigma


def size_limit(m, sigma, remaining, minimum_prime, repeat_allowed):
    """Bound n via the first remaining-1 minimum prime factors, counting multiplicity."""
    minima = [minimum_prime, minimum_prime] if repeat_allowed else [minimum_prime]
    while len(minima) < remaining - 1:
        minima.append(nextprime(minima[-1]))
    minima = minima[:remaining - 1]
    k, j = prod(minima), prod(p+1 for p in minima)
    h = 2*m*k - sigma*j
    assert h > 0
    bound = m * sigma * j * k // h
    assert bound < LIMIT
    return bound


def four_distinct(m, sigma, remaining, last, primes, counts):
    deficit = 2*m - sigma
    assert deficit > 0
    if EXCESS % gcd(2*m, sigma):
        return
    low = max(last, sigma // deficit, EXCESS) + 1
    i = bisect_left(primes, low)
    smallest = primes[i:i + remaining]
    if len(smallest) < remaining:
        smallest = [low] * remaining
    if sigma * prod(p+1 for p in smallest) <= 2*m*prod(smallest):
        return
    k, j = prod(smallest[:-1]), prod(p+1 for p in smallest[:-1])
    h = 2*m*k - sigma*j
    if h > 0 and m*sigma*j*k < LIMIT*h:
        return
    counts[remaining] += 1
    if remaining == 2:
        # The actual intervals all use the direct integer-pair solver. An
        # unexpected wide interval would require an explicitly certified factorization.
        check_pair(m, sigma, deficit, EXCESS, low, {}, set(), counts)
        return
    left, right = low, 2*remaining*m // deficit + 1
    while left < right:
        p = (left + right) // 2
        if sigma*(p+1)**remaining > 2*m*p**remaining:
            left = p + 1
        else:
            right = p
    high = left - 1
    if high < low:
        return
    assert high <= primes[-1]
    for i in range(bisect_left(primes, low), bisect_right(primes, high)):
        tail = primes[i:i+remaining]
        assert len(tail) == remaining
        if sigma * prod(q+1 for q in tail) <= 2*m*prod(tail):
            break
        p = primes[i]
        four_distinct(m*p, sigma*(p+1), remaining-1, p, primes, counts)


def verify():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    small_divisor_check()
    high_start = nextprime(EXCESS)
    assert high_start == 2311
    for (a, b) in ((0, 0), (2, 0), (0, 2)):
        m, s = prefix(a, b)
        bound = size_limit(m, s, 7-a-b, high_start, (a, b) == (0, 0))
        print('Excluded low-prime exponents', (a, b), 'size bound', bound)
    primes = prime_list(1500000)
    for a, b in ((2, 1), (1, 2)):
        counts = Counter()
        m, s = prefix(a, b)
        four_distinct(m, s, 4, high_start-1, primes, counts)
        print('Excluded low-prime exponents', (a, b), 'terminal-pair checks', counts['scanned pair equations'])
    for a, b, high in ((1, 0, 2917), (0, 1, 2903), (1, 1, 5333)):
        m, s = prefix(a, b)
        size_limit(m, s, 7-a-b, nextprime(high), True)
        print('Retained low-prime exponents', (a, b), 'first high prime interval', high_start, high)


if __name__ == '__main__':
    verify()
