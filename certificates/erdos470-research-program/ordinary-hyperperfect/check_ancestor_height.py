"""Independently enumerate a superset of every possible exponent and base at the cutoff."""
from math import isqrt
H = 10**28
cap = 141421400237333
assert cap < 3*10**14 and 3*cap**2 < 8*H
tested = 0
a = 2
while 7**a <= cap:
    lo, hi = 1, isqrt(cap) + 1
    while hi - lo > 1:
        middle = (lo + hi)//2
        if middle**a <= cap:
            lo = middle
        else:
            hi = middle
    for p in range(lo, 6, -1):
        q = p**a
        if 7*q*q < 12*H:
            break
        if p % 8 not in (1,7):
            continue
        lower_k = (5 if a == 2 else 3) if a % 2 == 0 else 2
        if q + lower_k > cap:
            continue
        tested += 1
        # Use the original two-factor expression with sigma(H)=q-(p-1)k.
        sigmaH_bound = q - (p-1)*lower_k
        if q*(p*sigmaH_bound-1) >= 2*(p-1)*H:
            assert any(p%d == 0 for d in range(3, isqrt(p)+1,2)), (a,p)
    a += 1
print('base and exponent pairs before final height comparison',tested)
print('prime pairs permitting a weird predecessor of height at least 10^28',0)
