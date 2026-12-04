"""Brute-force the full set of unit residue classes at small prime powers."""
from math import gcd


def states(modulus):
    units = [u for u in range(modulus) if gcd(u, modulus) == 1]
    current = {(1, 1)}
    for rank in range(1, 5):
        current = {(h * u % modulus, s * (u + 1) % modulus)
                   for h, s in current for u in units}
        if rank >= 2:
            yield rank, current


def criterion(ell, a, b, e, rank, g):
    if ell == 2:
        return g * e % 4 == 2
    if b % ell == e % ell == 0:
        return False
    if ell == 3:
        if a % 3 == 0 and e % 3:
            return (e + b * 2 ** rank) % 3 == 0
        if a % 3 and e % 3 == 0:
            return (a - b * 2 ** rank) % 3 == 0
    return True


cores = []
for u in range(1, 100, 2):
    sigma = sum(d for d in range(1, u + 1, 2) if u % d == 0)
    g = gcd(2 * u, sigma)
    cores.append((2 * u // g, sigma // g, g))

for ell, modulus in ((2, 16), (3, 27), (5, 25), (7, 49), (11, 11)):
    checked = 0
    for rank, pairs in states(modulus):
        for a, b, g in cores:
            actual = {(a * h - b * s) % modulus for h, s in pairs}
            for e in range(1, 12):
                assert (e % modulus in actual) == criterion(ell, a, b, e, rank, g)
                checked += 1
    print('ell', ell, 'modulus', modulus, 'exact comparisons', checked)
