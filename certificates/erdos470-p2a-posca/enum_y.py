"""Enumerate odd 31-smooth squares y = prod p^(2k_p), p in {3,...,31}, 0 <= 2k_p <= EMAX, that are deficient with
D/(2y) < THR (D = 2y - sigma(y)), THR = 3.8147e-6 ~ 2/524287 (needed for two exterior primes 524287 < p < q).
Exact rational pruning: ratio of the chosen part times the sup over the remaining primes."""
import sys
from fractions import Fraction as F
PR = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
def sig(p, a): return (p**(a + 1) - 1) // (p - 1)
EMAX = int(sys.argv[1]); LOW = 2 - 2 * F(2, 524287)
sup = [F(1)] * (len(PR) + 1)
for i in range(len(PR) - 1, -1, -1):
    p = PR[i]; sup[i] = sup[i + 1] * F(sig(p, EMAX), p**EMAX)
out = []
def rec(i, y, s):
    r = F(s, y)
    if r >= 2: return
    if i == len(PR):
        if r > LOW: out.append(y)
        return
    if r * sup[i] <= LOW: return
    p = PR[i]
    for e in range(0, EMAX + 1, 2):
        rec(i + 1, y * p**e, s * sig(p, e))
rec(0, 1, 1)
out.sort()
for y in out: print(y)
print("count", len(out), file=sys.stderr)
