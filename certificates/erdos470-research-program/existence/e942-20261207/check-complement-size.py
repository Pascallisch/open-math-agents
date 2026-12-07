"""Verify the two rational separations and residue for arbitrary complementary support."""
from pathlib import Path
from runpy import run_path

package = run_path(str(Path(__file__).with_name("check-two-terminal-heights.py")))
c, b = package["prefix"]()
separator = package["separator"]
limit = 10**133
shift = 157
assert 0 < shift < b < c < 2*b
first = separator(c, b, limit)
base_limit = 4 * first * limit
assert shift * base_limit < b
second = separator(c, b, limit * base_limit)
upper = 6 * second * limit**2
least = (-shift * pow(c, -1, b)) % b
assert 0 < upper < 10**668 <= least < 10**669
print("complement cap", limit)
print("first separator denominator", first)
print("second separator denominator", second)
print("upper bound and least allowed residue in digits", len(str(upper)), len(str(least)))
