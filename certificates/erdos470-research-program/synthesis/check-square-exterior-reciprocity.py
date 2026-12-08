"""Check the small offset table and signed seed examples by integer arithmetic."""
from itertools import combinations
from math import gcd


def first_offset(period, sign):
    for d in range(-2, 1720):
        if (d + sign + 12) % period or gcd(d, 1155) != 1:
            continue
        available = [a for a in range(2, 11, 2) if gcd(d + a, 1155) == 1]
        if len(available) >= 2:
            return d, list(combinations(available, 2))
    raise AssertionError("no local offset found")


assert first_offset(144, -2) == (134, [(2, 8)])
assert first_offset(144, 2) == (274, [(4, 10)])
assert first_offset(288, -2) == (1718, [(6, 8)])
assert first_offset(288, 2) == (274, [(4, 10)])
T = 547 * 1291
K = 385 * T - 1
assert (K % 23, pow(K, 11, 23)) == (20, 22)
assert (K % 47, pow(K, 23, 47)) == (17, 1)
assert (385 % 41, K % 7) == (16, 6)
print("Four local offset rows and the two seed symbol tests verified.")
