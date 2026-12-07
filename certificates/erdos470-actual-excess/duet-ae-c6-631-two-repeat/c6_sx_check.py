# AE-C6: where is the largest S_X, and is the limit (B(X-1) + AX)/(B(X-1) - AX) an integer there?
# S_X (mine) = largest integer strictly below the limit; floor(limit) is one more exactly when the limit is an integer.
from fractions import Fraction
import c6_nodes as n, c6_term as t
best = []
def rec(A, B, path, k):
    if k == n.NS - 1:
        if A * n.U2n >= B * n.U2d:
            for X in t.XP:
                if A * X**3 <= B * (X - 1)**3: break
                if X in path: continue
                num = B * (X - 1); den = num - A * X
                if den > 0:
                    lim = Fraction(num + A * X, den)
                    best.append((int((num + A * X - 1) // den), lim.denominator == 1, float(lim), tuple(path), X))
        return
    for s in n.kids(A, B, path[-1], n.NS - k): rec(A * (s + 1), B * s, path + [s], k + 1)
for s1, s2 in n.units(): rec(n.c.A0 * (s1 + 1) * (s2 + 1), n.c.B0 * s1 * s2, [s1, s2], 2)
best.sort(reverse=True)
for b in best[:5]: print('S_X %d  limit integer %s  limit %.9f  node %s  X %d' % b)
print('integer limits anywhere:', sum(1 for b in best if b[1]), 'of', len(best))
# Posca's open5.py S_X is another quantity: the largest u = min(s, Y) with rho (u/(u-1))^2 >= 1, rho = AX/(B(X-1)) when
# rho < 1, i.e. about 1/(1 - sqrt(rho)) = (1 + sqrt(rho))/(1 - rho); mine is the largest s < (1 + rho)/(1 - rho).
# Since sqrt(rho) > rho the two differ by about sqrt(rho)/(1 + sqrt(rho)) ~ 1/2: Posca's is the looser, both are valid.
def posca_SX(A, B, X):
    rn, rd = A * X, B * (X - 1)
    lo, hi = 2, 4
    while rn * hi * hi >= rd * (hi - 1)**2: hi *= 2
    while hi - lo > 1:
        m = (lo + hi) // 2
        if rn * m * m >= rd * (m - 1)**2: lo = m
        else: hi = m
    return lo
mx = [0, 0]; diffs = {}
def rec2(A, B, path, k):
    if k == n.NS - 1:
        if A * n.U2n >= B * n.U2d:
            for X in t.XP:
                if A * X**3 <= B * (X - 1)**3: break
                if X in path: continue
                num = B * (X - 1); den = num - A * X
                if den > 0:
                    m1 = int((num + A * X - 1) // den); m2 = posca_SX(A, B, X)
                    mx[0] = max(mx[0], m1); mx[1] = max(mx[1], m2); diffs[m2 - m1] = diffs.get(m2 - m1, 0) + 1
        return
    for s in n.kids(A, B, path[-1], n.NS - k): rec2(A * (s + 1), B * s, path + [s], k + 1)
for s1, s2 in n.units(): rec2(n.c.A0 * (s1 + 1) * (s2 + 1), n.c.B0 * s1 * s2, [s1, s2], 2)
print('max S_X: mine %d, Posca-formula %d; (Posca - mine) distribution %s' % (mx[0], mx[1], sorted(diffs.items())))
