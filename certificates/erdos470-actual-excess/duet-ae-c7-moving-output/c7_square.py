# AE-C7 first replay (Claude Duet), written from the theorem's statement, not from check-one-output.py.
# Square case: every repeated height is 2 (d = 3), so each repeated base r solves r^2 + r + 1 = 3^eps L^j (eps in {0, 1},
# j >= 1), one singleton q = 1 (mod 4), q >= 5, index <= 6/5.  Abundance needs 6/5 * prod over the bases of
# (1 + 1/r + 1/r^2) >= 2.  Exact product for j <= JX; for j > JX, at most two bases per j (one per eps; r -> r^2+r+1 is
# strictly increasing), each with r^2 + r + 1 >= L^j, so r + 1 > L^(j/2), and log(1 + 1/r + 1/r^2) < 1/r + 1/r^2.
# Tail bound: sum_{j > JX} 2 (1/r_j + 1/r_j^2) with r_j = ceil(L^(j/2)) - 1 >= L^(j/2) - 1, bounded by a geometric series.
# N is odd, so a repeated base is an odd prime; the exact part admits every odd r >= 3 (not only primes), which only
# over-counts. The tail admits every integer.
from fractions import Fraction
from math import isqrt, exp
def bases(L, JX):
    out = []
    for j in range(1, JX + 1):
        for eps in (0, 1):
            M = 3**eps * L**j; disc = 4 * M - 3; s = isqrt(disc)
            if s * s == disc and (s - 1) % 2 == 0 and (s - 1) // 2 >= 3 and ((s - 1) // 2) % 2 == 1: out.append(((s - 1) // 2, eps, j))
    return out
def tail_log_bound(L, JX):
    # r_j >= L^(j/2) - 1; for j > JX: 1/r + 1/r^2 <= (1/r)(1 + 1/r) and r_j >= R := L^((JX+1)/2) - 1 grows by sqrt(L) per j
    tot = 0.0
    j = JX + 1
    while True:
        r = L**(j / 2) - 1
        term = 2 * (1 / r + 1 / r**2); tot += term
        if term < 1e-25: break        # later terms shrink by a factor >= sqrt(7) each, so the rest is < 1e-25
        j += 1
    return tot * (1 + 1e-9) + 1e-24
for L in (7, 13, 19, 37, 31, 43):
    for JX in (3, 6):
        B = bases(L, JX)
        P = Fraction(1)
        for r, e, j in B: P *= Fraction(r * r + r + 1, r * r)
        t = tail_log_bound(L, JX)
        idx = 1.2 * float(P) * exp(t)
        print('L %2d JX %d bases %s  exact product %.9f  tail factor %.9f  index bound %.9f  %s' % (
            L, JX, [(r, e, j) for r, e, j in B], float(P), exp(t), idx, 'deficient' if idx < 2 else 'NOT excluded'))
