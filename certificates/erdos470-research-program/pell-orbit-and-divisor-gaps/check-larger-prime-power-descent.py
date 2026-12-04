"""Exact small-prime comparisons for denominators p*q**a with p < q."""
from fractions import Fraction
from math import gcd, isqrt, lcm


def prime(value):
    return value >= 2 and all(value % d for d in range(2, isqrt(value) + 1))


def prime_cutoff_margin(p, extra_prime=0):
    # Every contributing divisor occurs in the lcm of the odd integers up to p.
    scale = lcm(*range(1, p + 1, 2))
    profiles = [(1, 1)]
    for base in range(3, p + 1, 2):
        if not prime(base):
            continue
        powers = []
        power = 1
        while power <= p:
            if base != p or power == p:
                powers.append((power, (base * power - 1) // (base - 1)))
            power *= base
        profiles = [(h * power, sigma * block) for h, sigma in profiles
                    for power, block in powers]

    weights = [(t, scale // t) for t in range(1, p + 1, 2)]
    best = (0, 0)
    for h, sigma in profiles:
        if sigma >= 2 * h:
            continue
        if extra_prime and sigma * (extra_prime + 1) >= 2 * h * extra_prime:
            continue
        score = scale // p + sum(weight for t, weight in weights if h % t == 0)
        best = max(best, (score, h))
    return Fraction(2 * scale - best[0], scale), best[1]


exceptions = []
for p in range(3, 53, 2):
    if not prime(p):
        continue
    margin, _ = prime_cutoff_margin(p)
    assert margin >= Fraction(2, 79)
    for q in range(p + 2, 79, 2):
        if prime(q) and margin < Fraction(2, q):
            exceptions.append((p, q))
assert exceptions == [(3, 5), (5, 7), (7, 11), (11, 13), (17, 19)]
print('unconditioned exceptions', exceptions)

for p, q in exceptions:
    margin, winner = prime_cutoff_margin(p, q)
    deficit = Fraction(2, q) - margin
    print('p, q, maximizing lcm, conditioned margin, outstanding amount',
          p, q, winner, margin, deficit)
    if deficit <= 0:
        continue
    assert deficit <= Fraction(1, p * q)
    indices = []
    for v in range(p, p * q + 1, 2 * p):
        if gcd(v, q) != 1:
            continue
        sigma = sum(t for t in range(1, v + 1, 2) if v % t == 0)
        indices.append((Fraction(sigma * q, v * (q - 1)), v))
    saturated_index, at_v = max(indices)
    assert saturated_index < 2
    print('largest saturated index for V <= pq', saturated_index, 'at', at_v)

p = 53
bounds = [Fraction(4, 3) * Fraction(p, p - 4) ** 3 * Fraction(p, p - 1) ** 3,
          Fraction(13, 9) * Fraction(p, p - 1) ** 3]
assert max(bounds) < 2 - Fraction(4, p)
print('two scarce-divisor bounds at p=53', *bounds)
