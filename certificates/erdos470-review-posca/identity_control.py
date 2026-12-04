"""Planted check of the two t-identities for arbitrary (A,B) with C := A sigma(U) - B U (any sign):
   t = A q sigma(V) - B (q-1) V,  t y = A sigma(V) + C (q-1),  t sigma(y) = B V + C q."""
import random
from sympy import divisor_sigma, primerange
rnd = random.Random(1); pr = list(primerange(5, 400)); n = 0
for _ in range(3000):
    q = rnd.choice(pr); b = rnd.randint(1, 6); y = q ** b
    V = 1
    for _ in range(rnd.randint(1, 4)):
        r = rnd.choice(pr)
        if r != q: V *= r ** rnd.randint(1, 3)
    A, B = rnd.randint(1, 100), rnd.randint(1, 100)
    U = V * y; C = A * int(divisor_sigma(U)) - B * U
    sV, sy = int(divisor_sigma(V)), int(divisor_sigma(y))
    t = A * q * sV - B * (q - 1) * V
    assert t * y == A * sV + C * (q - 1) and t * sy == B * V + C * q
    n += 1
print("t-identities hold on", n, "random planted (U, A, B, C)")
