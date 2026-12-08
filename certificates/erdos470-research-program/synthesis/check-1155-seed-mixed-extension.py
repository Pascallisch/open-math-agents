"""Exact factor and integer-root certificate for the two-block mixed case."""
from itertools import combinations
from math import gcd, isqrt, prod


def trial_prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n) + 1))


seed = 547 * 1291
d = 385 * seed - 1
M = d * (d + 1)
R = M * M + (d + 2) * M + 1
large = 8779687314067468864421
factors = (31, 71, 601, 470461, large)
assert prod(factors) == R and len(set(factors)) == len(factors)
assert all(trial_prime(p) for p in factors[:-1])

# Full factorization of large-1 and a Lucas primality certificate.
predecessor = (2, 2, 5, 227, 17027, 972263, 116815723)
assert prod(predecessor) == large - 1 and all(map(trial_prime, predecessor))
assert pow(2, large - 1, large) == 1
assert all(gcd(pow(2, (large - 1) // q, large) - 1, large) == 1
           for q in set(predecessor))

divisors = sorted(prod(c) for k in range(len(factors) + 1)
                  for c in combinations(factors, k))
assert len(divisors) == len(set(divisors)) == 32
solutions = []
for g in divisors:
    discriminant = d*d + 4*(d + g)
    h = isqrt(discriminant)
    if h*h != discriminant or (d + h) % 2:
        continue
    v = (d + h) // 2
    t, remainder = divmod(d*(v*v + v + 1) + 1, g)
    assert g == v*v - d*v - d and remainder == 0
    solutions.append((g, v, t))

assert [(g, v) for g, v, _ in solutions] == [(1, d + 1), (R, (d + 1)**2)]
assert (d + 1) % 5 == 0
print("32 positive divisors; admissible integer triples (g, squared base, singleton):")
for entry in solutions:
    print(*entry)
