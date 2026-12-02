"""Test all completions of the closest triple for each small penultimate deficit."""
from collections import Counter
from math import gcd, prod
from flint import fmpz

A = 21_685_120
B = 21_686_049
SEED = (23_761, 1_327_561, 728_549_539)


def divisors(n):
    factors = fmpz(n).factor()
    assert all(p.is_prime() and e > 0 for p, e in factors)
    assert prod(int(p)**e for p, e in factors) == n
    result = [1]
    for p, e in factors:
        result = [z * int(p)**k for z in result for k in range(e + 1)]
    return result


def verify(limit):
    p, q, r = SEED
    a = B*p*q*r
    b = A*(p+1)*(q+1)*(r+1)
    d = a-b
    assert d == 384_331 and gcd(a,b) == 1
    discriminant = (a*b+b-a)**2 - 4*a*b*b
    counts = Counter()
    for j in range(1, limit+1, 6):
        # A completion has a*u*v = b*(u+1)*(v+1) = 1 mod j.
        if gcd(j, a*b) != 1:
            continue
        if j > 1 and fmpz(discriminant).jacobi(j) < 0:
            continue
        constant = a*b + d*j
        factors = divisors(constant)
        counts['factorizations'] += 1
        counts['divisors'] += len(factors)
        for first in factors:
            if first*first >= constant or (b+first) % d:
                continue
            u = (b+first)//d
            if u <= r or u % 6 != 1:
                continue
            v, rem = divmod(b + constant//first, d)
            if rem or v % 6 != 1:
                continue
            assert u < v and a*u*v - b*(u+1)*(v+1) == j
            counts['ordered u,v'] += 1
            w, rem = divmod(b*(u+1)*(v+1)-1, j)
            if rem or w <= v or w % 6 != 1:
                continue
            assert a*u*v*w+1 == b*(u+1)*(v+1)*(w+1)
            print('ordered completion', u, v, w, flush=True)
            counts['completions'] += 1
    print('seed', SEED, 'penultimate deficits through', limit, 'counts', dict(counts))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    verify(1_000)
