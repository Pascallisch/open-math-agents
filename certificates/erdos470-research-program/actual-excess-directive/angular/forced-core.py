"""Exact certificates for the first mixed-prime example and its periodic extension."""
from itertools import product
from math import gcd, isqrt, prod

def prime(n):
    return n > 1 and all(n % k for k in range(2, isqrt(n) + 1))

def parameters(t):
    s = 120*t*t - 64*t + 13
    u = 3*s + 8
    return s, (u-30*t, u, u+30*t-16)

s, primes = parameters(5)
a = (s+1)//2
outside = prod(primes)
e = s*(prod(p+1 for p in primes)-outside) - outside
assert (s, a, e, primes) == (2693, 1347, 5118, (7937, 8087, 8221))
assert a == 3*449 and prime(449) and all(map(prime, primes)) and gcd(s*a, 13) == 1
certificates = {
    3: [9,81,449,1347,8221,24663,218349,221967,655047,1814409,
        5443227,10691139,10893189,32073417],
    13: [39,4041,8087,71433,73989,201601,320619,682929,946179,
         3563713,3691229,4100109,10691139,33221061,34070569,46328269,
         424834371,602267497],
}
for c, terms in certificates.items():
    base = (a*c)**2 * outside
    assert len(terms) == len(set(terms))
    assert all(0 < x < base and base % x == 0 for x in terms)
    assert sum(terms) == e*a*c*c
    print('Forced divisor of B:', c, 'terms:', len(terms), 'sum:', sum(terms))

def transfers(m, primes):
    for weights in product((0, 1, 3, 4), repeat=3):
        if m < 3*sum(weights) < 2*m and sum(x*y for x,y in zip(weights,primes)) % m == 0:
            yield weights

# Both sides are polynomials of degree at most six.
for t in range(7):
    s, ps = parameters(t)
    assert s*(prod(p+1 for p in ps)-prod(ps))-prod(ps) == 2*s-268

surviving = []
for t in range(117):
    s, primes = parameters(t)
    a = (s+1)//2
    if a%3 or a%9==0 or s%13==0 or gcd(prod(primes),117)>1:
        continue
    assert all(next(transfers(m, primes), None) is not None for m in (9, 13))
    surviving.append(t)
assert surviving == [2,5,11,14,29,32,38,41,50,68,77,83,92,110]
print('Residues covered modulo 117:', *surviving)
# Certificates for the two uniform inequalities at t >= 8, by differences.
assert 120*8**2-64*8+13 > 268*13 + 8*(30*8+24)
assert 120*(2*8+1)-64 > 8*30
