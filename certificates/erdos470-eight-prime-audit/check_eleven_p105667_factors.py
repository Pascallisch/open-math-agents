"""Independent fixed-p check by factorization, with a prime-level discriminant sieve.

Run the default interval 1..10,000,000 or pass two inclusive deficiency bounds.
Requires python-flint. All factor and primality certificates use exact arithmetic.
"""
from array import array
from collections import Counter
from math import gcd, isqrt
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_eleven_penultimate import M, SIGMA, divisors, is_prime


def smallest_prime_factors(limit):
    smallest = array('I', range(limit+1))
    for i in range(2, isqrt(limit)+1):
        if smallest[i] == i:
            for n in range(i*i, limit+1, i):
                if smallest[n] == n:
                    smallest[n] = i
    return smallest


def check(first, last):
    assert 1 <= first <= last <= 10_000_000
    p = 105667
    a, z = M*p//3, SIGMA*(p+1)//6
    d = a-z
    assert (a, z, d) == (1752905319319, 1752905318400, 919)
    delta = (z*(a+1)-a)**2-4*a*z*z
    small = smallest_prime_factors(last)
    usable = bytearray(last+1)
    usable[1] = 1
    counts = Counter()
    prime_pairs = []
    for h in range(1, last+1):
        if h != 1:
            ell = small[h]
            k = h//ell
            if not usable[k] or gcd(ell, a*z) > 1:
                continue
            # For repeated ell, the weaker prime-level condition was checked at k.
            if k % ell and pow(delta % ell, (ell-1)//2, ell) not in (0, 1):
                continue
            usable[h] = 1
        if h < first:
            continue

        counts['factorizations'] += 1
        value = z*a+d*h
        factors = divisors(value)
        counts['divisors'] += len(factors)
        for x in factors:
            if x*x >= value:
                continue
            q, remainder = divmod(x+z, d)
            if remainder or q <= p:
                continue
            r, remainder = divmod(value//x+z, d)
            assert not remainder and q < r
            assert a*q*r-z*(q+1)*(r+1) == h
            counts['integer pairs'] += 1
            s, remainder = divmod(z*(q+1)*(r+1)-1, h)
            assert remainder or s <= r, (h, p, q, r, s)
            if is_prime(q) and is_prime(r):
                prime_pairs.append((h, q, r, remainder))
    counts['prime pairs'] = len(prime_pairs)
    print(first, last, dict(counts), flush=True)
    print('Prime middle pairs (h,q,r,terminal remainder)', prime_pairs, flush=True)
    return counts


if __name__ == '__main__':
    if len(sys.argv) == 3:
        check(*map(int, sys.argv[1:]))
    else:
        assert len(sys.argv) == 1
        check(1, 10_000_000)
