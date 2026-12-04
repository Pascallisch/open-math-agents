"""Verify smooth repunits, subset certificates, and the unconditional tail."""
from fractions import Fraction
from itertools import product
from math import isqrt, prod
from pathlib import Path
import json

from sympy import integer_nthroot


def prime(value):
    return value >= 3 and value % 2 and all(
        value % candidate for candidate in range(3, isqrt(value) + 1, 2)
    )


def geom(base, length):
    return (base**length - 1) // (base - 1)


def smooth_values(base, primes, limit):
    if not primes:
        yield base
        return
    first, *rest = primes
    while base <= limit:
        yield from smooth_values(base, rest, limit)
        base *= first


def strip(value, primes):
    exponents = []
    for prime in primes:
        power = 0
        while value % prime == 0:
            value //= prime
            power += 1
        exponents.append(power)
    return value, exponents


outputs = [p for p in range(3, 60, 2) if prime(p)]
lengths = sorted({n for q in outputs for n in range(3, q, 2) if (q-1) % n == 0})
cutoff = 10**16
bounds = {}
counts = {}
bases = set()
for ell in (n for n in lengths if prime(n)):
    split = [q for q in outputs if (q-1) % ell == 0]
    limit = geom(cutoff, ell)
    count = 0
    for ramified in (1, ell):
        for value in smooth_values(ramified, split, limit):
            count += 1
            base, _ = integer_nthroot(value, ell - 1)
            if 3 <= base <= cutoff and geom(base, ell) == value and prime(base):
                bases.add(base)
    counts[ell] = count
    euler = 8
    for p in split:
        factor = 2
        while p * (factor-1)**(2*(ell-1)) < factor**(2*(ell-1)):
            factor += 1
        euler *= factor
    bounds[ell] = euler

bases = sorted(bases)
exponents = {
    p: [n-1 for n in lengths if strip(geom(p, n), outputs)[0] == 1] for p in bases
}
witness_file = Path(__file__).with_name("square-output-59-witnesses.json")
witnesses = {int(g): parts for g, parts in json.loads(witness_file.read_text()).items()}
for gate, parts in witnesses.items():
    remaining, es = strip(gate, bases)
    assert remaining == 1
    sig = prod(geom(p, e+1) for p, e in zip(bases, es))
    assert sig >= 2*gate
    assert len(parts) == len(set(parts)) and all(0 < d < gate and gate % d == 0 for d in parts)
    assert sum(parts) in (gate, sig - 2*gate)

largest = Fraction()
record = 0
box_count = 0
covered = 0
for es in product(*([0] + exponents[p] for p in bases)):
    box_count += 1
    n = prod(p**e for p, e in zip(bases, es))
    if any(n % gate == 0 for gate in witnesses):
        covered += 1
        continue
    index = Fraction(prod(geom(p,e+1) for p,e in zip(bases,es)), n)
    if index > largest:
        largest, record = index, n

tail = Fraction(sum(bounds.values()), isqrt(cutoff))
assert largest/(1-tail) < 2
print("cutoff", cutoff, "lengths", lengths, "values", counts, "tail coefficients", bounds)
print("exact allowed exponents", exponents, "certified semiperfect divisors", sorted(witnesses))
print("finite supports", box_count, "covered", covered, "largest remaining", record, largest)
print("tail log <=", tail, "all-n index after exclusions <=", largest/(1-tail))
