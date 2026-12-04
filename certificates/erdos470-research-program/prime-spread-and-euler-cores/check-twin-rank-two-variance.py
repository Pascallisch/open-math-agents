"""Exhaustive Euler-prime elimination at bounded square part in the zero phase."""
from math import gcd, prod
from sympy import divisors, factorint, isprime

limit = 100000
count = 0
cores = []
for s in range(3, limit + 1, 6):
    m = s*s
    factors = factorint(s)
    sigma = prod((p**(2*e + 1) - 1)//(p - 1) for p, e in factors.items())
    delta = 2*m - sigma
    if delta <= 0:
        continue
    candidates = set(factors) | set(factorint(sigma))
    for h in divisors(m):
        if h % 4 != 3:
            continue
        q, rem = divmod(sigma + 8*h, delta)
        if not rem and q > 1 and q % 4 == 1 and isprime(q):
            candidates.add(q)
    for q in candidates:
        if q % 4 != 1 or factors.get(q, 0) % 2:
            continue
        e = 2*factors.get(q, 0)
        n = m*q
        sigma_n = sigma//((q**(e + 1) - 1)//(q - 1))*((q**(e + 2) - 1)//(q - 1))
        count += 1
        h = gcd(n, sigma_n)
        c = n//h
        if 2*n - sigma_n == 8*h and c % 12 == 3:
            cores.append((n, h, c, q, s))
assert count == 26371
assert not cores
print("Odd square parts s <=", limit, "with 3|s; exact Euler-prime tests:", count)
print("Cores of reduced deficiency eight and reduced denominator 3 modulo 12:", len(cores))
