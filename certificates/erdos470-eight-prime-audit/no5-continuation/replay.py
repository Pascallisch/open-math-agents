"""Replay an inclusive interval for the eighth prime, using the checked project pair solvers."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from math import gcd
from pathlib import Path
import sys

p = ArgumentParser(description=__doc__)
p.add_argument("certificates", type=Path, help="Path to erdos470-eight-prime-audit")
p.add_argument("lower", type=int)
p.add_argument("upper", type=int)
p.add_argument("--batch", type=int, default=100)
args = p.parse_args()
if not 112000 <= args.lower <= args.upper < 160000 or args.batch < 1 or not __debug__:
    p.error("Use assertions and an inclusive interval inside [112000,159999].")
sys.path.insert(0, str(args.certificates.resolve()))
from check_eleven_distinct_lower import check_lower_pair, divisor_pairs
from check_eleven_distinct import M, S, prime_list, verify

assert list(divisor_pairs(3, 62, 23, Counter())) == [(5, 7)]
counts = Counter()
for hi in range(args.upper, args.lower-1, -args.batch):
    lo = max(args.lower, hi-args.batch+1)
    part = verify(lo, hi, check_lower_pair)
    counts.update(part)
    print("Interval", lo, hi, dict(part), flush=True)
print("Total", dict(counts), flush=True)
primes = [p for p in prime_list(args.lower-1) if p >= 105667]
eligible = [p for p in primes if gcd(p+1, M//3) == 1]
b = Fraction(942*105667**4 + 6, S*105667**4)
x = Fraction(1, eligible[-1])
assert b/4 < x < b
print("Conditional on higher intervals complete: remaining primes, eligible primes, largest eligible and floor of size bound",
      len(primes),len(eligible),eligible[-1],int(27*M/(x*(b-x)**3)),flush=True)
