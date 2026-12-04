"""Unbounded strips from the (107,137) box. For fixed a, T_z = 32 z(z-1) + 25 p q P1 > 0 and M = z + w - 1 > T_z
once w > T_z - z + 1, so M cannot divide T_z: every larger b fails. Symmetric in b with T_w.
For each class-I/II exponent a <= 10000, find the least b0(a) in its b-class with w > T_z - z + 1. If b0(a) <= 10000 + 20,
every b of that class is covered (box for b <= 10000, strip beyond). Report the largest A* such that all a <= A* in the
class are fully covered, and the symmetric B*."""
from gmpy2 import mpz
p, q, D, C = 107, 137, 32, 25; P1 = (p - 1) * (q - 1); K = C * p * q * P1
for (ar, br) in [(10, 15), (14, 3)]:
    Astar = None
    for a in range(ar, 10001, 20):
        z = mpz(p) ** (a + 1); T = D * z * (z - 1) + K
        b = br
        while mpz(q) ** (b + 1) <= T - z + 1: b += 20
        if b > 10000 + 20 - 1: break      # some b in (10000, b) not covered
        Astar = a
    Bstar = None
    for b in range(br, 10001, 20):
        w = mpz(q) ** (b + 1); T = D * w * (w - 1) + K
        a = ar
        while mpz(p) ** (a + 1) <= T - w + 1: a += 20
        if a > 10000 + 20 - 1: break
        Bstar = b
    print(f"class a=={ar} b=={br} (mod 20): every b covered for all a <= {Astar}; every a covered for all b <= {Bstar}")
