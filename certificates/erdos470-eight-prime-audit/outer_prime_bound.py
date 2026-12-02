"""Bound the smallest of the five outer primes using the verified spacing."""
from math import isqrt, prod

CORE = 815_634_435
CORE_SUM = 2 * CORE - 6
MINIMUM_SPACING = 815_634_426

def envelope_allows(first):
    third = first + MINIMUM_SPACING
    bases = (first, first + 2, third, third + 2, third + 4)
    return CORE_SUM * prod(p + 1 for p in bases) > 2 * CORE * prod(bases)

def prime(n):
    return n >= 3 and n % 2 == 1 and all(n % d for d in range(3, isqrt(n)+1, 2))

def check():
    lower, upper = CORE-4, 1_359_390_722
    assert envelope_allows(lower) and not envelope_allows(upper)
    while upper-lower > 1:
        middle = (lower+upper)//2
        if envelope_allows(middle):
            lower = middle
        else:
            upper = middle
    assert (lower, upper) == (991_200_102, 991_200_103)
    p = max(n for n in range(lower-100, lower+1) if prime(n))
    assert p == 991_200_083
    # A separate subset-sum proof gives E < 3p. Also E=6 or 30 mod 36.
    max_excess = max(e for e in range(3*p-36, 3*p) if e%36 in (6,30))
    assert max_excess == 2_973_600_246
    print('largest possible first outer prime', p, 'upper bound on excess', max_excess)

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    check()
