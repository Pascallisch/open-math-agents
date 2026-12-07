"""AE-P9 checks (Posca).  Prefix (A, B), shift c, last pair X < Y primes, z = X^a, w = Y^b.
 (1) R := (D z - A Y)(D w - A X) - identity residual  equals  (X-1)(Y-1)(A B + c D), D = AXY - B(X-1)(Y-1).
 (2) normalised defect tau = D/A satisfies tau = X/w + Y/z - (1 - c(X-1)(Y-1)/A)/(z w) exactly; hence for
     c = -1 always, and for c > 0 when A > c(X-1)(Y-1):  0 < tau < X/w + Y/z, so z < 2Y/tau or w < 2X/tau.
 (3) planted solutions (alpha sigma(Q) - beta Q = c, c in {157, 1, -1}) with varying prefixes satisfy (2) and
     the moving-prefix linear condition A sigma(X^a) sigma(Y^b) - B X^a Y^b = c.
 (4) c = -1, D = A B (R = 0): no (z, w) with z = X^a, w = Y^b, a, b >= 1, distinct primes, B >= 2."""
import sys, os, random
from fractions import Fraction as F
sys.path.insert(0, os.path.abspath('../ae'))
from ae_search import sig, isprime
from sympy import mod_inverse
from math import gcd
random.seed(9)
P = [p for p in range(3, 3000) if isprime(p)]
# (1) symbolic identity on random integers
for _ in range(20000):
    A, B, c, X, Y, z, w = (random.randint(1, 10**12) for _ in range(7))
    D = A * X * Y - B * (X - 1) * (Y - 1)
    resid = A * (X * z - 1) * (Y * w - 1) - (X - 1) * (Y - 1) * (B * z * w + c)     # = 0 iff equation holds
    assert (D * z - A * Y) * (D * w - A * X) - D * resid == (X - 1) * (Y - 1) * (A * B + c * D)
print("(1) (Dz-AY)(Dw-AX) = (X-1)(Y-1)(AB+cD) + D*residual: 20000/20000 random integer checks")
# (3) planted solutions
n = dict(planted=0, cut_ok=0, zside=0, wside=0, Dpos=0, RgtAB=0)
while n['planted'] < 3000:
    k = random.randint(2, 5); hs = sorted(random.sample(P, k + 2))
    pre = hs[:k]; X, Y = sorted(hs[k:]); a, b = random.randint(2, 5), random.randint(2, 5)
    H = 1; S = 1
    for p in pre: H *= p; S *= p + 1
    z, w = X**a, Y**b; Q = H * z * w; SQ = S * sig(X, a) * sig(Y, b)
    if gcd(SQ, Q) != 1: continue
    c = random.choice([157, 1, -1])
    al = (c * mod_inverse(SQ, Q)) % Q; be = (al * SQ - c) // Q
    if be <= 0: continue
    A, B = al * S, be * H
    assert A * sig(X, a) * sig(Y, b) - B * z * w == c
    D = A * X * Y - B * (X - 1) * (Y - 1); assert D > 0; n['Dpos'] += 1
    tau = F(D, A)
    assert tau == F(X, w) + F(Y, z) - (1 - F(c * (X - 1) * (Y - 1), A)) / (z * w)
    if c == -1 or A > c * (X - 1) * (Y - 1):
        assert 0 < tau < F(X, w) + F(Y, z)
        assert z < 2 * Y / tau or w < 2 * X / tau
        n['cut_ok'] += 1; n['zside'] += z < 2 * Y / tau; n['wside'] += w < 2 * X / tau
    if c == -1 and D > A * B: n['RgtAB'] += 1; assert Y > B * X * X
    n['planted'] += 1
print("(3)", n)
# (4) c = -1 zero resultant: construct D = A B with A < B; check no prime-power solutions
cnt = 0
for X in P[:60]:
    for Y in P[:120]:
        if Y <= X: continue
        for B in range(2, X + Y - 1):          # A < B needs B < X + Y - 1
            num = B * (X - 1) * (Y - 1); den = X * Y - B
            if den <= 0 or num % den: continue
            A = num // den
            if not A < B: continue
            D = A * X * Y - B * (X - 1) * (Y - 1); assert D == A * B
            for a in range(1, 6):
                for b in range(1, 6):
                    assert A * sig(X, a) * sig(Y, b) - B * X**a * Y**b != -1
            cnt += 1
print(f"(4) c=-1, D=AB: {cnt} constructed prefixes, no prime-power solution (a,b<=5); forced Y=B X^a / X=B Y^b impossible")
