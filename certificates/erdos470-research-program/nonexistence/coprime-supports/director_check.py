"""Generate the rank-21 proof tree independently and check finite positive controls."""
from fractions import Fraction
from itertools import islice
from math import gcd, isqrt, prod


def prime(q):
    return q >= 3 and q % 2 == 1 and all(q % d for d in range(3, isqrt(q) + 1, 2))


def available(last, prefix):
    q = last + 2
    while True:
        if prime(q) and all((q + 1) % p for p in prefix):
            yield q
        q += 2


def rank_cover(prefix, remaining, numerator, denominator):
    if not remaining:
        assert numerator < 2 * denominator
        return 1
    source = available(prefix[-1] if prefix else 1, prefix)
    window = list(islice(source, remaining))
    visited = 1
    while numerator * prod(q + 1 for q in window) >= 2 * denominator * prod(window):
        q = window.pop(0)
        visited += rank_cover(prefix + (q,), remaining - 1, numerator*(q+1), denominator*q)
        window.append(next(source))
    return visited


def control(primes):
    assert primes == sorted(set(primes)) and all(prime(p) for p in primes)
    n = prod(primes)
    s = prod(p + 1 for p in primes)
    assert gcd(n, s) == 1
    assert 2*n < s and s*primes[-1] < 2*n*(primes[-1]+1)
    return n, s


def forest_block(prefix, modulus, residue, lower):
    eligible = [q for q in range(lower, isqrt(lower**3) + 1)
                if prime(q) and q % modulus == residue
                and all((q+1) % p for p in prefix)]
    color = {}
    for q in eligible:
        prior = [p for p in color if (q+1) % p == 0]
        assert len(prior) <= 1
        color[q] = 1-color[prior[0]] if prior else 0
    classes = [[q for q in eligible if color[q] == i] for i in (0, 1)]
    chosen = max(classes, key=lambda qs: sum(Fraction(1, q) for q in qs))
    assert len(chosen) > 0
    assert 2*sum(Fraction(1, q) for q in chosen) >= sum(Fraction(1, q) for q in eligible)
    assert gcd(prod(prefix + chosen), prod(q+1 for q in prefix + chosen)) == 1
    return len(eligible), len(chosen)


if __name__ == '__main__':
    assert rank_cover((), 21, 1, 1) == 12
    bases = [5,7,11,17,23,31,37,47,53,71,103,107,113,127,151,157,163,173,191,193,227,233]
    n, s = control(bases)
    print('rank cover and positive control', 12, len(bases), s-2*n)
    n, s = control(bases[:-1]+[331,911])
    assert n % 48 == 47 and s % 35 == 2 and (s-2*n-2) % 1680 == 0
    print('core 35 congruences', n % 48, s % 35, (s-2*n-2) % 1680)
    for m, b in ((3,1),(8,3),(11,10),(13,1)):
        print('forest for modulus', m, forest_block([5,7],m,b,51))
