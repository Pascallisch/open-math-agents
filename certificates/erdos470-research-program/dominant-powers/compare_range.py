"""Compare independent cubic search receipts with an exact arithmetic positive control."""

import argparse
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('python_result', type=Path)
parser.add_argument('native_result', type=Path)
args = parser.parse_args()
primary = json.loads(args.python_result.read_text())
lines = [line.split() for line in args.native_result.read_text().splitlines()]
counts = {row[0]: int(row[1]) for row in lines if len(row) == 2}
points = [list(map(int, row[1:])) for row in lines if row[0] == 'point']
assert counts['endpoint'] == primary['inclusive_prime_endpoint'] == 100_000_000
assert counts['odd_primes'] == primary['odd_primes'] == 5_761_454
assert counts['curve_points'] == len(points)
assert points == primary['integral_curve_points'] == [[89, 162, 591, 507091]]
assert counts['small_hits'] == counts['curve_hits'] == 0
assert primary['full_equation'] == [] and primary['small_cofactors'] == 1904
q, excess, y, sigma_h = points[0]
assert 1 + q + q*q + q**3 - excess*q == 2*y*y
assert sigma_h == (1+3+9)*(1+197+197**2)
assert q**3 - excess*(q-1) == 690713
assert sigma_h != q**3 - excess*(q-1)
# q=5, h=63 gives a positive dominant exact cube immediately outside the target range.
assert (1+5+25+125)*(1+3+9)*(1+7) - 2*125*63 == 474
print('Both prime counts, every integral curve point, and both complete absence claims agree.')
