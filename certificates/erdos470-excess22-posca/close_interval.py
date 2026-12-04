"""Close an UNTESTED penultimate interval printed by search22.py.

  python3 close_interval.py c k q1,q2,...,q_{k-2} LO HI
Tests every prime p in [LO, HI] as the penultimate prime after the given prefix and
solves the last prime exactly (same equation as search22.py).
"""
import sys
from sympy import primerange, isprime
from search22 import KL, last_prime, ok_prime, weird_check

c, k = int(sys.argv[1]), int(sys.argv[2])
pre = [int(x) for x in sys.argv[3].split(',')]
lo, hi = int(sys.argv[4]), int(sys.argv[5])
assert len(pre) == k - 2
K, L = KL(c)
P1, P2 = K, L
for q in pre: P1 *= q*q + q + 1; P2 *= q*q
n = sol = 0
for p in primerange(lo, hi + 1):
    if not ok_prime(p): continue
    n += 1
    q = last_prime(P1 * (p*p + p + 1), P2 * p * p)
    if q and q > p and isprime(q):
        sol += 1
        print("SOLUTION", pre + [p, q], weird_check(c, pre + [p, q])[2:])
print(f"c={c} k={k} prefix={pre} penultimate in [{lo},{hi}] primes_tested={n} solutions={sol}")
