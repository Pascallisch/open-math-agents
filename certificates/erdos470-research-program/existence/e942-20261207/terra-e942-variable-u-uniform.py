#!/usr/bin/env python3
"""Exact replay: variable singleton coefficient window; no primality package."""
from math import gcd, isqrt

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))

factors = [(317, 4), (967, 1), (991, 1), (997, 1), (1033, 1), (1051, 1)]
assert all(prime(p) for p, _ in factors)
G = S = 1
for p, e in factors:
    G *= p**e
    S *= sum(p**j for j in range(e+1))
A, B = 104*S, 105*G
assert (G, S, A, B) == (10474549978375555387852087, 10559979565394502416543744, 1098237874801028251320549376, 1099827747729433315724469135)
assert gcd(G,S) == gcd(S,105*157) == 1
assert B*631 - A*632 < 0
assert 630*B - 631*A < 0
u0 = 943
defect = (B-A)*u0-A
assert defect > 0
rmax = (B*u0-1)//defect # strict r*defect < B*u0
assert rmax == 2586
hits=[]
for r in range(943, rmax+1):
    upper_den=(r-1)*B-r*A
    lower_den=r*r*B-(r*r+r+1)*A
    assert upper_den > 0 and lower_den > 0
    lo=(A*(r*r+r+1)+lower_den-1)//lower_den
    hi=(r*A-1)//upper_den
    if max(lo,u0)<=hi:
        hits.append((r, max(lo,u0), hi))
assert hits == [(972,2396,2396),(976,2372,2372)]
assert all(not prime(r) for r,_,_ in hits)
# Previously unsaved r=1879 exact interval certificate.
r=1879
ld=r*r*B-(r*r+r+1)*A
ud=(r-1)*B-r*A
assert (A*(r*r+r+1)+ld-1)//ld == 1094
assert (r*A-1)//ud == 1093
print('verified G, sigma(G), seed primality and gcd checks')
print('r upper bound:', rmax)
print('all integer (r, u_min, u_max) survivors:', hits)
print('r=1879: u_min=1094, u_max=1093')
print('no prime exceptional r in the stated coefficient-window regime')
