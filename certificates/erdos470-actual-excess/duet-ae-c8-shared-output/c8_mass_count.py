# Minimal number of further distinct odd prime bases >= LO needed to reach a target mass,
# taking the smallest primes first (maximal sum of log(p/(p-1)) per base).
import math, sys
from sympy import nextprime
def need(target, lo):
    s, n, p = 0.0, 0, nextprime(lo - 1)
    while s < target:
        s += math.log(p / (p - 1)); n += 1; last = p; p = nextprime(p)
    return n, last, s
T = math.log(5 / 3)
for lo in (101, 211):
    a = need(T - math.log(3 / 2), lo)
    b = need(T - math.log(5 / 4), lo)
    print(f"LO={lo}: with base 3: target {T-math.log(1.5):.4f} -> {a[0]} bases (up to {a[1]}, mass {a[2]:.4f});"
          f" without 3: target {T-math.log(1.25):.4f} -> {b[0]} bases (up to {b[1]}, mass {b[2]:.4f})")
