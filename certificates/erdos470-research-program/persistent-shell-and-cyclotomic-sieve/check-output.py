"""Exact checks for the fixed-kernel Jacobi countercontrol."""
from math import isqrt

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))

D = -77 * 67
q, inert, split = 24527, 13, 3559753
assert all(prime(n) for n in (q, inert, split))
assert q*q + q + 1 == inert**2 * split
assert pow(D, (inert-1)//2, inert) == inert-1
assert pow(D, (split-1)//2, split) == 1
assert (2*q+1) % inert
print('Prime input', q, 'has inert factor', inert, 'of exact valuation 2, and a split factor', split)
