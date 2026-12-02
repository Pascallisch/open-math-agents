"""Independently exclude the two low primes together using the final product congruence."""

from argparse import ArgumentParser
from bisect import bisect_left
from collections import Counter
from math import gcd, isqrt, lcm, prod


SIZE = 10**28
BANDS = (
    (2311, 2440, 18, 8998, 43041),
    (2441, 2620, 19, 8404, 21612),
    (2621, 2800, 27, 10306, 15264),
    (2801, 2999, 23, 7483, 7207),
    (3000, 3391, 48, 12018, 4836),
)


def sieve(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p*p::p] = bytes(len(flags[p*p::p]))
    return [p for p, prime in enumerate(flags) if prime]


def next_primes(z, sigma, count, last, primes):
    a = 384 * sigma
    d = 385 * z - a
    assert d > 0
    low = max(last + 1, a // d + 1)
    for i in range(bisect_left(primes, low), len(primes)):
        p = primes[i]
        if a * (p + 1)**count <= 385 * z * p**count:
            return
        if gcd(sigma, p) == 1 and gcd(z, p + 1) == 1:
            yield p
    raise ArithmeticError('Prime sieve ended before the abundance upper bound')


def admissible(z, sigma, count, last, primes):
    a = 384 * sigma
    assert 385 * z > a
    low = max(last + 1, a // (385 * z - a) + 1)
    minima = []
    i = bisect_left(primes, low)
    while i < len(primes) and len(minima) < count:
        p = primes[i]
        if gcd(z, p + 1) == 1:
            minima.append(p)
        i += 1
    if len(minima) < count:
        minima = [low + 2*j for j in range(count)]
    k = prod(minima[:-1])
    j = prod(p + 1 for p in minima[:-1])
    if a * j * (minima[-1] + 1) <= 385 * z * k * minima[-1]:
        return False
    denominator = 385 * z * k - a * j
    if denominator <= 0:
        return True
    low = max(k * minima[-1], (SIZE + 1155*z - 1) // (1155*z))
    high = k * (a*j - 385) // denominator
    b = a * 2**count
    modulus = lcm(294912, b // gcd(b, 385))
    residue = -pow(z, -1, modulus)
    return low + (residue - low) % modulus <= high


def final_product(z, sigma, last, stats):
    a = 384 * sigma
    d = 385 * z - a
    assert d > 0
    low = max(last + 1, a // d + 1)
    high = (a + isqrt(a*(a+d) - 385*d)) // d
    if high < low:
        return

    b = 4 * a
    modulus = lcm(294912, b // gcd(b, 385))
    residue = -pow(z, -1, modulus)
    size = (SIZE + 1155*z - 1) // (1155*z)

    # The product p*q(p) decreases where q(p) >= p and d*p > a.
    def product_at(p):
        return p * (a*(p+1) - 385) // (d*p - a)

    minimum = max(size, product_at(high))
    start = minimum + (residue - minimum) % modulus
    # Near the pole of q(p), examine p directly. Beyond the split, examine
    # products T congruent to the necessary residue. Both intervals are exhaustive.
    direct = 0
    while low + direct <= high and (product_at(low + direct) - start) // modulus + 1 > direct:
        direct = min(high - low + 1, 2 * direct + 1)
    split = low + direct
    for p in range(low, split):
        q, remainder = divmod(a*(p+1) - 385, d*p - a)
        assert remainder or q <= p or p*q < size, (z, p, q)
    stats['direct integers'] += direct
    if split > high:
        return

    for value in range(start, product_at(split) + 1, modulus):
        pair_sum, remainder = divmod(d*value + 385, a)
        assert remainder == 0
        pair_sum -= 1
        discriminant = pair_sum * pair_sum - 4 * value
        if discriminant > 0:
            root = isqrt(discriminant)
            if root * root == discriminant and (pair_sum - root) % 2 == 0:
                p = (pair_sum - root) // 2
                assert not split <= p <= high, (z, p, (pair_sum + root) // 2)
        stats['candidate products'] += 1


def verify(band):
    if not __debug__:
        raise RuntimeError('Enable integer certificate assertions')
    primes = sieve(240000)
    total = Counter()
    for index, (first, last, n1, n2, n3) in enumerate(BANDS, 1):
        if band and band != index:
            continue
        stats = Counter()
        for q in (p for p in primes if first <= p <= last):
            z1 = 1153 * 1163 * q
            s1 = 1154 * 1164 * (q + 1)
            stats['first primes'] += 1
            for t in next_primes(z1, s1, 4, q, primes):
                z2 = z1 * t
                s2 = s1 * (t + 1)
                if not admissible(z2, s2, 3, t, primes):
                    continue
                stats['ordered prefixes'] += 1
                for x in next_primes(z2, s2, 3, t, primes):
                    z = z2 * x
                    s = s2 * (x + 1)
                    if admissible(z, s, 2, x, primes):
                        stats['terminal prefixes'] += 1
                        final_product(z, s, x, stats)
        assert (stats['first primes'], stats['ordered prefixes'], stats['terminal prefixes']) == (n1, n2, n3)
        print('First primes', first, 'through', last, dict(stats), flush=True)
        total.update(stats)
    if band is None:
        assert (total['first primes'], total['ordered prefixes'], total['terminal prefixes']) == (135, 47209, 91960)
        print('Totals', dict(total))


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--band', type=int, choices=range(1, 6))
    verify(parser.parse_args().band)
