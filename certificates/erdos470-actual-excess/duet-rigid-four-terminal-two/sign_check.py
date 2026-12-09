"""Exact sanity check of section 8 (i): A < 0 < C at the corner of the domain (P = 3L >= 6, Delta >= 2, offsets >= -2),
for every offset triple and a grid of heights.  A = (L-1)S - LH, C/W^2 = (L-1)S - L - Delta/6.  Not a proof."""
from fractions import Fraction as Fr
from itertools import product
OFFS = [(2, 4, 8), (-2, 2, 4), (-2, 2, 8), (-2, 4, 8)]
bad = 0; n = 0
for off in OFFS:
    for hts in product((1, 2, 3, 7, 9), repeat=3):
        if sum(hts) < 9: continue
        for P in (6, 9, 30, 300):
            for D in (2, 3, 5, 50):
                x = P + D; L = Fr(P, 3)
                H = 1; S = 1
                for c, a in zip(off, hts):
                    H *= (x + c)**a; S *= sum((x + c)**i for i in range(a + 1))
                A = (L - 1)*S - L*H; C = (L - 1)*S - L - Fr(D, 6)
                n += 1
                if not (A < 0 < C): bad += 1; print("BAD", off, hts, P, D, A < 0, C > 0)
print("cases", n, "bad", bad)
