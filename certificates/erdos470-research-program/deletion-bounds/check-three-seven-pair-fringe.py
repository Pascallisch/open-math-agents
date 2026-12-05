"""Tiny true proper-divisor controls for the 3,7 pair proof and explicit constants."""

from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod


def divisors(factors):
    return sorted(prod(p**i for (p, _), i in zip(factors, exponents)) for exponents in product(*(range(e + 1) for _, e in factors)))


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def subset_bits(values):
    bits = 1
    for v in values:
        bits |= bits << v
    return bits


B = 271
low = {2, 5, 6, 14, 15, 18, 23, 26, 42, 45, 54, 126, 135}
assert not any(f + 2 in low for f in low)
for a, b in [(4, 2), (4, 3), (5, 2), (6, 3)]:
    proper = divisors([(3, a), (7, b)])[:-1]
    raw = subset_bits(proper)
    s = sum(proper)
    assert raw ^ ((1 << (s + 1)) - 1) == sum(1 << i for i in low | {s - i for i in low})
print('Exact 3,7 properly represented profiles:', [(4, 2), (4, 3), (5, 2), (6, 3)], 'low holes', sorted(low))

width = Fraction(2657, 3969)
assert width > Fraction(3, 7) and width + Fraction(3, 7) > 1
assert width > Fraction(7, 27) and width + Fraction(7, 27) > Fraction(7, 9)
assert width + Fraction(7, 27) + Fraction(7, 9) > 1
assert width + Fraction(7, 27) + Fraction(7, 9) + 1 > Fraction(7, 3)

seed = set(divisors([(3, 4), (7, 2)])[:-1])
H = 3969
old_s = sum(seed)
K = old_s - B
tested = 0
for p, r in [(2213, 2309), (2237, 2539), (2543, 2657)]:
    assert prime(p) and prime(r) and (H + K) < 3 * p < 3 * r <= 3 * K
    for e, f in [(1, 1), (2, 1), (1, 3), (4, 5)]:
        all_proper = set(divisors([(3, 4), (7, 2), (p, e), (r, f)])[:-1])
        assert seed < all_proper
        total = old_s
        for coin in sorted(all_proper - seed):
            assert coin <= total - B, (p, r, e, f, coin, total)
            total += coin
        assert total == sum(all_proper)
        tested += 1
print('Independent sorted-coin certificates for', tested, 'true two-large-prime and arbitrary-power examples.')

for j in (1, 2, 3):
    a, b = 6 * 7**j - 1, 3 ** (j + 1) - 1
    H = 3**a * 7**b
    S = (3**(a + 1) - 1) // 2 * ((7**(b + 1) - 1) // 6)
    G = 21 ** (j + 1)
    assert H > max(2**87, 1000 * G * (G + B)) and gcd(H, S) == G
    assert S % 2 == 0 and H > 2 * G * (2 * G + B)
    print('Exact input j, a, b, G, count, prime floor digits:', j, a, b, G, G - 1, len(str(S - H - B)))
