"""Replay the core's full fringe, four multiples, interval fold and rank constants."""

from fractions import Fraction
from itertools import product
from math import gcd, prod

from sympy import divisors as factor_divisors, primerange


core_primes = (3, 7, 11, 13)
core = 3003**2
divisors = sorted(prod(p**e for p, e in zip(core_primes, exponents)) for exponents in product(range(3), repeat=4))
sigma = sum(divisors)
proper_sum = sigma - core
gamma = gcd(core, sigma)
assert len(divisors) == 81 and (core, proper_sum, gamma) == (9018009, 9017190, 819)
bits = 1
for coin in divisors[:-1]:
    bits |= bits << coin
missing = (2, 5, 6, proper_sum - 6, proper_sum - 5, proper_sum - 2)
assert bits == ((1 << (proper_sum + 1)) - 1) ^ sum(1 << n for n in missing)
shifts = {}
for p in core_primes:
    excess = sigma // (1 + p + p * p) - gamma * p
    assert 7 <= excess <= proper_sum - 7 and bits >> excess & 1
    shifts[p] = excess

profiles = 0
for w in range(100, 154):
    for deficit in (1, 3):
        total = w - deficit
        sums = set(range(7, total - 6)) | {0, 1, 3, 4, total - 4, total - 3, total - 1, total}
        assert sums | {2 + a for a in sums} == set(range(total + 3))
        for p in primerange(3, (w + total - 13) // 3 + 1):
            offsets = sorted({p * a + endpoint for a in sums for endpoint in (0, w)})
            assert max(v - u for u, v in zip(offsets, offsets[1:])) <= total - 13
            profiles += 1

floor = (sigma - 13) // 3
assert floor == 6011728
assert Fraction(gamma * (sigma - 13), core) > 6 * 272
assert Fraction(2 * gamma * (sigma - 13), core) > 6 * 273
mean_offset = Fraction(sum(3 * i - 1 for i in range(1, 273)), 273)
assert mean_offset > 406
assert 406 * (6000000 + 300) > 300 * (6000000 + 816)
assert Fraction(819 + 13, 3) < 300
print(f'V={core}, sigma={sigma}, S={proper_sum}, gamma={gamma}, missing={missing}')
print(f'represented excesses upon raising one core exponent: {shifts}')
print(f'{profiles} exact offset-gap profiles; threshold={floor}, required remaining primes >=274, mean offset={mean_offset}')


def subset_bits(coins):
    state = 1
    for coin in coins:
        state |= state << coin
    return state


def max_gap(coins):
    gap = 0
    previous = 0
    for coin in coins:
        gap = max(gap, coin - previous)
        previous += coin
    return gap


def full_center(state, end):
    width = end - 13
    one_bits = (1 << width) - 1
    return (state >> 7) & one_bits == one_bits


def check_true_pair():
    w, p, r = 315, 211, 223
    proper_w = factor_divisors(w)[:-1]
    sw = sum(proper_w)
    assert full_center(subset_bits(proper_w), sw)
    assert w + sw - 13 < 3 * p and p < r <= sw - 13
    first = w * p
    first_proper = factor_divisors(first)[:-1]
    reserved = sorted(first_proper + [r])
    assert full_center(subset_bits(reserved), sum(reserved))
    remaining = [r * d for d in first_proper if d != 1]
    all_coins = sorted(reserved + remaining + [first])
    assert all_coins == factor_divisors(first * r)[:-1]
    assert full_center(subset_bits(all_coins), sum(all_coins))
    assert max_gap(first_proper[1:]) <= max_gap(first_proper) + 1 <= p
    for e in range(1, 9):
        p_block = factor_divisors(w * p**e)[:-1]
        assert max_gap(p_block) <= p**e
        assert r * max_gap(p_block) <= sum(p_block) - 13
        for f in range(1, 9):
            combined = factor_divisors(w * p**e * r**f)[:-1]
            previous = factor_divisors(w * p**e * r**(f - 1))[:-1]
            raised = [w * p**e * r**(f - 1)] + [r**f * d for d in p_block]
            assert sorted(previous + raised) == combined
    print(f'actual controls W={w}, p={p}, r={r}, full final central interval [7,{sum(all_coins)-7}]; 64 exponent-layer inventories')


def check_409():
    lower = proper_sum - 13
    assert lower == 9017177
    assert Fraction(819 * lower, 2 * core) > Fraction(815, 2)
    assert Fraction(1638 * lower, 2 * core) > Fraction(819, 2)
    block_minorant = sum(210 * j + 3 * i for j in range(9) for i in range(48 if j < 8 else 24))
    assert block_minorant == 350460
    exact = []
    for phase in range(210):
        offsets = [d for d in range(1, 1891) if gcd(phase + d, 210) == 1][:408]
        assert len(offsets) == 408
        assert all(d >= 210 * (k // 48) + 3 * (k % 48) for k, d in enumerate(offsets))
        exact.append((sum(offsets), max(offsets), phase))
    assert min(x[0] for x in exact) == 361834 and max(x[1] for x in exact) == 1792
    assert Fraction(350460, 340704) > Fraction(lower + 1890, lower + 832)
    print(f'all 210 residue phases checked; minimum actual offset sum={min(x[0] for x in exact)}, largest final offset={max(x[1] for x in exact)}')
    print(f'proved >=409 fresh primes above {lower}, with >=204 in a single dyadic shell')


check_true_pair()
check_409()
