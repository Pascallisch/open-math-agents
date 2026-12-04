"""Reconstruct the full UNTESTED list of `search22.py c k CAP` without enumerating penultimate primes;
the lower-bound prime is found by bisection instead of a nextprime walk (same value).
Same recursion and bounds as search22.search; at r == 2 it only computes [max(lo_q, CAP+1), hi] when hi > CAP.
(search22.py printed only the first 50 of its intervals.)"""
import sys
from sympy import nextprime
from search22 import KL, ok_prime
c, k, cap = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
K, L = KL(c); unt = []
def rec(chosen, P1, P2):
    r = k - len(chosen); last = chosen[-1] if chosen else 22
    q = nextprime(last)
    f = lambda x: P1 * (x*x + x + 1) - P2 * x * x
    if f(q) >= 1:   # same q as search22's nextprime loop: f is decreasing past its vertex
        assert P2 > P1
        a = q; b = 2 * q
        while f(b) >= 1: b *= 2
        while b - a > 1:      # f(a) >= 1, f(b) < 1
            m = (a + b) // 2
            if f(m) >= 1: a = m
            else: b = m
        q = nextprime(a)
        assert f(q) < 1
    if r == 2:
        def feas(x): return P1 * (x*x + x + 1)**2 > P2 * x**4
        if not feas(q): return
        hi = q
        while feas(2 * hi): hi *= 2
        a, b = hi, 2 * hi
        while b - a > 1:
            m = (a + b) // 2
            if feas(m): a = m
            else: b = m
        if a > cap: unt.append((tuple(chosen), max(q, cap + 1), a))
        return
    while P1 * (q*q + q + 1)**r > P2 * q**(2*r):
        if ok_prime(q): rec(chosen + [q], P1 * (q*q + q + 1), P2 * q * q)
        q = nextprime(q)
rec([], K, L)
print(f"c={c} k={k} cap={cap} untested_intervals={len(unt)}")
for u in unt: print("UNTESTED prefix=%s penultimate_prime_in=[%d,%d]" % u)
