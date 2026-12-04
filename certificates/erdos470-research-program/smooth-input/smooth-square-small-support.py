"""Verify the zero- and one-exterior-prime parts for positive odd excess at most 121."""
from math import isqrt
from pathlib import Path

here = Path(__file__).resolve().parent
primes = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
total = square_candidates = 0
for row in (here / 'smooth-input-31-certificates.txt').read_text().splitlines():
    n, *witness = map(int, row.split())
    excess = sum(witness)
    assert excess > 0
    total += 1
    for cofactor in range(1, 121 // excess + 1, 2):
        candidate = n * cofactor
        if isqrt(candidate)**2 != candidate:
            continue
        y = candidate
        for p in primes:
            while y % p == 0:
                y //= p
        if y == 1:
            square_candidates += 1
assert total == 1479 and square_candidates == 0
lines = (here / 'smooth-small-signed-124.txt').read_text().splitlines()
solutions = [list(map(int, line.split())) for line in lines if len(line.split()) == 5 and
             all(part.lstrip('-').isdigit() for part in line.split())]
assert len(solutions) == 47 and all(excess % 2 == 0 for n, excess, h, q, a in solutions)
print('31-smooth primitive roots checked', total, 'square candidates', square_candidates)
print('signed one-exterior solutions checked', len(solutions), 'odd excesses', 0)
