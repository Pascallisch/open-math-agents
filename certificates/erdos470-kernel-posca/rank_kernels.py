"""Rank odd kernels K for the construction N = K*Q, gcd(K,Q)=1, every prime of Q > E,
sigma(K) < E, sigma(N) = 2N + E.  Then every divisor of N that is <= E divides K, and
those sum to sigma(K) < E, so N is not semiperfect: an exact solution is odd weird.

Equation: sigma(K) sigma(Q) = 2 K Q + E.  With g = gcd(sigma(K), 2K) we need g | E,
so the least admissible excess is E0 = g * (floor(sigma(K)/g) + 1).
Rigorous index bound: Q with j distinct primes, all > E, has
    sigma(Q)/Q < prod_{j smallest primes p > E} p/(p-1)          (any exponents),
and a solution needs sigma(Q)/Q > 2K/sigma(K).  j_min(K, E) is the least such j.
(For squarefree Q the bound uses (p+1)/p and can only increase j_min.)

  python3 rank_kernels.py KMAX [EXTRA_MULTIPLES] [TOP]
"""
import sys
from fractions import Fraction
from math import gcd

KMAX = int(sys.argv[1]); EXTRA = int(sys.argv[2]) if len(sys.argv) > 2 else 0
TOP = int(sys.argv[3]) if len(sys.argv) > 3 else 40
JCAP = 60

sig = [0] * (KMAX + 1)
for d in range(1, KMAX + 1):
    for mlt in range(d, KMAX + 1, d):
        sig[mlt] += d
PLIM = 60 * (2 * KMAX) + 10**5
isp = bytearray([1]) * (PLIM + 1); isp[0] = isp[1] = 0
for i in range(2, int(PLIM**0.5) + 1):
    if isp[i]: isp[i*i::i] = bytes(len(range(i*i, PLIM + 1, i)))
primes = [i for i in range(3, PLIM + 1) if isp[i]]
from bisect import bisect_right

def jmin(K, E, exponent_free=True):
    target = Fraction(2 * K, sig[K])
    r = Fraction(1); i = bisect_right(primes, E); j = 0
    num, den = 1, 1
    while j < JCAP:
        if i >= len(primes): return None
        p = primes[i]; i += 1; j += 1
        if exponent_free: num *= p; den *= p - 1
        else: num *= p + 1; den *= p
        if num * sig[K] > 2 * K * den:
            return j
    return None

rows = []
for K in range(3, KMAX + 1, 2):
    s = sig[K]
    if s >= 2 * K: continue
    g = gcd(s, 2 * K)
    for t in range(EXTRA + 1):
        E = g * (s // g + 1 + t)
        j = jmin(K, E)
        if j is not None:
            rows.append((j, E, K, s, g))
rows.sort()
print(f"odd deficient K <= {KMAX}; E = least multiples of g=gcd(sigma(K),2K) above sigma(K) (+{EXTRA} more); j_min <= {JCAP}")
print("j_min  K  sigma(K)  2K-sigma(K)  g  E  j_min(squarefree)")
for j, E, K, s, g in rows[:TOP]:
    print(j, K, s, 2 * K - s, g, E, jmin(K, E, False))
