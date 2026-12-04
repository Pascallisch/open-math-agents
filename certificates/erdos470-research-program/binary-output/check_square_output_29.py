"""Exact small-prime-output inputs in odd squares, with a geometric tail."""
from fractions import Fraction
from math import prod, isqrt
from sympy import integer_nthroot

boundary = 10**14
outputs = (3, 5, 7, 11, 13, 17, 19, 23, 29)
lengths = sorted({j for q in outputs for j in range(3, q, 2) if (q-1)%j == 0})
assert lengths == [3, 5, 7, 9, 11]


def geom(p, n):
    return (p**n-1)//(p-1)


def smooth(m):
    for p in outputs:
        while m % p == 0:
            m //= p
    return m == 1


def prime(m):
    return m >= 3 and m%2 and all(m%d for d in range(3,isqrt(m)+1,2))


def values(maximum, primes, base):
    if not primes:
        yield base
        return
    first, *rest = primes
    while base <= maximum:
        yield from values(maximum, rest, base)
        base *= first


candidates = set()
tested = {}
for ell in (3,5,7,11):
    nonramified = [q for q in outputs if q % ell == 1]
    maximum = geom(boundary,ell)
    count = 0
    for m in (1,ell):
        for value in values(maximum,nonramified,m):
            count += 1
            p, _ = integer_nthroot(value,ell-1)
            if 3 <= p <= boundary and geom(p,ell) == value and prime(p):
                candidates.add(p)
    tested[ell] = count

exponents = {p:max(n-1 for n in lengths if smooth(geom(p,n))) for p in sorted(candidates)}
upper = prod(Fraction(geom(p,e+1),p**e) for p,e in exponents.items())
# Each root family has <4*2*11^3/sqrt(boundary) tail log-index.
assert 11**20 < 7*10**20
tail = Fraction(4*4*2*11**3, isqrt(boundary))
assert upper/(1-tail) < 2
witness = 3**2*5**2*7**2
sig = prod(geom(p,3) for p in (3,5,7))
assert sig > 2*witness and sig == 3*13*19*31
print("input cutoff",boundary,"successor lengths",lengths)
print("enumerated cyclotomic values",tested)
print("maximum allowable exponent by base",exponents)
print("finite index",upper,"<",float(upper))
print("tail log <=",tail,"complete index <=",float(upper/(1-tail)))
print("sharp control N,sigma(N)",witness,sig)
