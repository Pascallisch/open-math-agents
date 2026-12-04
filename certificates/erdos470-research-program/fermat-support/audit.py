"""Independent integer-sieve and divisor-sum audit. Run with Python 3.8+."""

from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import json


limit = 10**6
prime = bytearray([1]) * (limit + 2)
prime[:2] = bytes(2)
for d in range(2, isqrt(limit + 1) + 1):
    if prime[d]:
        prime[d*d::d] = bytes((limit + 1 - d*d)//d + 1)


def stripped(n, factors=(2, 5, 17, 257, 65537)):
    for a in factors:
        while n % a == 0:
            n //= a
    return n


assert not (2**32 + 1) % 641 and 2**64 > limit**2
small_mass = Q()
maximum_index = Q(1)
eligible_count = blocks = cubes = 0
for m in range(2, limit+1, 2):
    if stripped(m) != 1:
        continue
    eligible_count += 1
    small_mass += Q(1, m)
    p = m-1
    if not prime[p]:
        continue
    blocks += 1
    exponent = 1
    if stripped(p*p + 1) == 1:
        assert p <= 7 and stripped(p**4 + 1) > 1
        exponent = 3
        cubes += 1
    maximum_index *= Q(p**(exponent+1)-1, p**exponent * (p-1))

# Use the looser ratio 1000002/1000000 and compare by cross multiplication.
tail = (Q(4, 3) - small_mass) * Q(limit + 2, limit)
assert (eligible_count, blocks, cubes) == (261, 50, 2)
assert 0 < tail < 1 and 100000 * maximum_index < 198071 * (1-tail)
assert 198071 * 52 < 103 * 100000

all_factors = (2, 3, 5, 17, 257, 65537)
for factors, upper_mass, missing, cap, counts in (
        (all_factors, 2, (3, 5), Q(1963,1000), (976,256,2)),
        ((2,3,17,257,65537), Q(8,5), (3,), Q(193,100), (364,100,0))):
    mass = Q()
    largest = Q(1)
    eligible = prime_count = cube_count = 0
    for n in range(2, limit+1, 2):
        if stripped(n, factors) != 1:
            continue
        mass += Q(1, n)
        eligible += 1
        p = n-1
        if not prime[p]:
            continue
        prime_count += 1
        e = 1
        if stripped(p*p+1, factors) == 1:
            cube_count += 1
            assert p in (3,7) and stripped(p**4+1, factors) != 1
            e = 3
        if p not in missing:
            largest *= sum(Q(1, p**i) for i in range(e+1))
    assert (eligible,prime_count,cube_count) == counts
    assert largest < cap * (1 - (upper_mass-mass)*Q(limit+2,limit))

for group in ([5,11,17,23], [5,11,23,29,41]):
    ceiling = Q(198071*27,100000*40)
    for p in group:
        assert stripped(p*p+1, all_factors) != 1
        ceiling *= Q(p+1,p)
    assert ceiling < Q(194,100)

one = []
for r in range(5, 104, 6):
    if prime[r] and (r+1) % 9 and stripped((r+1)//3) == 1:
        assert stripped(r*r+1) > 1
        one.append(r)
assert one == [5, 11, 23, 29, 47, 59, 101]

# Exact overlap from divisor multiples, independently of the input factorization.
overlap = 100001
sigma = [0] * overlap
for d in range(1, overlap, 2):
    for n in range(d, overlap, 2*d):
        sigma[n] += d
fermat_abundant = 0
for n in range(1, overlap, 2):
    value = sigma[n]
    if stripped(value) == 1:
        assert 52 * value < 103 * n
    if value <= 2*n:
        continue
    k = 0
    while value % 3 == 0:
        k += 1
        value //= 3
    if stripped(value) == 1:
        assert k and (k != 1 or any(n % r == 0 for r in one))
        assert n % 3 == 0 or (n % 5 == 0 and sigma[n] % 5 == 0 and k >= 6)
        fermat_abundant += 1
assert sigma[19635] == 41472 and sigma[4725] == 9920
print("Direct enumeration agrees for", eligible_count, "small shifts,", blocks, "primes and", cubes, "cubes.")
print("The independent upper rational is below 198071/100000.")
print("Direct overlap through 99999 contains", fermat_abundant, "abundant odd integers with only Fermat odd outputs.")

control = json.loads(Path(__file__).with_name("control.json").read_text())
N = sigma_N = 1
three_bearing = []
for key, exponent in control["factorization"].items():
    p = int(key)
    assert prime[p] and exponent >= 1
    if p % 3 == 2:
        three_bearing.append(p)
    N *= p**exponent
    sigma_N *= (p**(exponent+1)-1)//(p-1)
assert (N, sigma_N) == (control["N"], control["sigma"])
assert N % 3 and N % 5 == 0 and sigma_N % 5 == 0
assert sigma_N % (3**6) == 0 and sigma_N % (3**7) != 0
assert sorted(three_bearing) == [5,11,17,23,29] and stripped(sigma_N,all_factors) == 1
omitted = control["omitted_proper_divisors"]
assert all(0 < d < N and N % d == 0 for d in omitted)
assert len(omitted) == len(set(omitted)) and sum(omitted) == sigma_N-2*N > 0
print("Sharpness control verified with", len(omitted), "proper divisors summing to its positive excess.")
