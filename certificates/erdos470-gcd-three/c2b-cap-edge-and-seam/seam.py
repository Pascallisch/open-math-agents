# Seam-centre identity check: for odd deficient X and odd U coprime to X,
#   E(XU) = X - D(X)/2   <=>   sigma(X) * (2 sigma(U) - 1) = 4 X U.
# Exhaustive over odd X < 3000 (deficient, D even) and odd U < 3000 coprime.
from sympy import divisor_sigma as sg
from math import gcd
cnt = hits = 0
for X in range(3, 3000, 2):
    sX = int(sg(X)); D = 2 * X - sX
    if D <= 0 or D % 2: continue
    for U in range(1, 3000, 2):
        if gcd(X, U) != 1: continue
        sU = int(sg(U)); E = sX * sU - 2 * X * U
        lhs = (E == X - D // 2); rhs = (sX * (2 * sU - 1) == 4 * X * U)
        assert lhs == rhs, (X, U)
        cnt += 1; hits += lhs
        if lhs: print("equality", X, U, "sigma(X)", sX, "v2", (sX & -sX).bit_length() - 1)
print("pairs", cnt, "equalities", hits)
