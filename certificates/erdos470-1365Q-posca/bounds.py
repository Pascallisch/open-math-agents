"""Exact size facts for 64*sigma(Q) = 65*(Q+1), all prime factors of Q > 2730.

Prints the least possible number of distinct prime factors (any exponents, using
sigma(p^a)/p^a < p/(p-1)) and the squarefree count (using (p+1)/p), with the
corresponding lower bounds on log10(Q).
"""
from fractions import Fraction
from math import log10
from sympy import nextprime

def least(f):
    r, p, k, lg = Fraction(1), 2730, 0, 0.0
    while r < Fraction(65, 64):      # need sigma(Q)/Q > 65/64 (strictly, since Q+1 > Q)
        p = nextprime(p); r *= f(p); k += 1; lg += log10(p)
    return k, p, lg

k1, p1, l1 = least(lambda p: Fraction(p, p - 1))
k2, p2, l2 = least(lambda p: Fraction(p + 1, p))
print(f"any exponents : omega(Q) >= {k1} (primes 2731..{p1}), log10(Q) > {l1:.1f}")
print(f"squarefree    : omega(Q) >= {k2} (primes 2731..{p2}), log10(Q) > {l2:.1f}")
