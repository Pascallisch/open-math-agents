"""Exact small control for the mixed rows, using only the standard library."""
from itertools import combinations
from math import isqrt, prod

def prime(n):
    return n > 1 and all(n % d != 0 for d in range(2, isqrt(n) + 1))

def add_coins(bits, coins, mask):
    for d in coins:
        if d < mask.bit_length():
            bits = (bits | (bits << d)) & mask
    return bits

core = 315
coins = [d for d in range(1, core) if core % d == 0]
W = sum(coins)
g = 3
Z = 103
bases = [p for p in range(Z, 2 * Z) if prime(p)][:16]
assert W == 309 and len(bases) == 4 * (g + 1)
assert bases[0] * g > W - 2 * g + 1
assert min(bases) <= W - 2 * g + 1
N = core * prod(bases)
without_one = [d for d in coins if d > 1]
one_rows = [p * d for p in bases for d in without_one]
pair_rows = [p * q * d for p, q in combinations(bases, 2) for d in without_one]
combined = coins + bases + one_rows + pair_rows
assert len(set(combined)) == len(combined)
assert all(0 < d < N and N % d == 0 for d in combined)
core_bits = add_coins(1, coins, (1 << (W + 1)) - 1)
assert all(core_bits >> n & 1 for n in range(g, W - g + 1))
target = 5 * Z**3
mask = (1 << (target + 1)) - 1
wanted = mask ^ ((1 << g) - 1)
start = add_coins(core_bits, bases + one_rows, mask)
assert start & wanted != wanted
repaired = add_coins(start, pair_rows, mask)
assert repaired & wanted == wanted
print('W,g,Z,m', W, g, Z, len(bases))
print('Pure first fold fails at', min(bases), 'mixed rows cover', g, 'through', target)
