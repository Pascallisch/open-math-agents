"""Exact four-layer coverage for arbitrary distinct odd factors on 1155."""

from collections import Counter
from hashlib import sha256
from math import gcd


core = 1155
divisors = [d for d in range(1, core+1) if core % d == 0]
total = sum(divisors)
gap = 2*core - total
digits = {0: ()}
for d in divisors:
    previous = tuple(digits.items())
    for value, subset in previous:
        digits.setdefault(value+d, subset+(d,))
assert (total,gap) == (2304,6)
assert set(range(0,2305,6))-set(digits) == {1152}
for u in range(3,385,2):
    assert gap*u in digits


def representation(u, v):
    for a in (total,total-1,total-3):
        remaining = (gap*u-a)*v
        lower = max(0, (remaining-total+u-1)//u)
        upper = min(total, remaining//u)
        for b in range(upper, lower-1, -1):
            c = remaining-b*u
            if b in digits and c in digits:
                return a,b,c
    raise ArithmeticError((u,v))


def check_subset(u, v, coefficients):
    selected = [u*v*d for d in divisors if d<core]
    for scale, value in zip((v,u,1),coefficients):
        selected.extend(scale*d for d in digits[value])
    n = core*u*v
    assert len(set(selected)) == len(selected) and sum(selected) == n
    assert all(0 < d < n and n%d == 0 for d in selected)


seen = []
shared = 0
constants = Counter()
exceptional = []
for u in range(385,770,2):
    if gcd(core,u) != 1:
        continue
    upper_v = 384 + (384*385)//(u-384)
    for v in range(u+2,upper_v+1,2):
        if gcd(core,v) != 1:
            continue
        assert gap*u*v <= total*(1+u+v)
        coefficients = representation(u,v)
        check_subset(u,v,coefficients)
        seen.append((u,v))
        shared += gcd(u,v) > 1
        constants[coefficients[0]] += 1
        if coefficients[0] != total:
            exceptional.append((u,v,coefficients))
assert len(seen) == 30299 and shared == 855 and max(v for u,v in seen) == 29951
assert constants == {2304:30294,2303:3,2301:2}
digest = sha256("".join(f"{u} {v}\n" for u,v in seen).encode()).hexdigest()
print("Finite pairs:",len(seen),"with common factor:",shared,"largest second block:",max(v for u,v in seen))
print("Sorted pair digest:",digest)
print("Five cases using a smaller first-layer coefficient:",exceptional)
