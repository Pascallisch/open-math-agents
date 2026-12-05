# Rank bounds after the full-mass chain (Lemma 9): first failure needs q > s_H - 183.
from fractions import Fraction as Fr
from math import prod
from sympy import divisors, primerange
def ptree(xs):
    xs = list(xs)
    while len(xs) > 1:
        xs = [xs[i] * xs[i + 1] if i + 1 < len(xs) else xs[i] for i in range(0, len(xs), 2)]
    return xs[0] if xs else 1
def sat_min(Y, L):
    """least t such that the t smallest primes > L, saturated (q/(q-1)), reach index 2 with Y."""
    sY = sum(divisors(Y)); need = Fr(2 * Y, sY)   # need prod q/(q-1) > need
    ps = list(primerange(L + 1, 40 * L))
    import math
    lo, hi = 1, len(ps)
    def ok(t):
        a = ptree(ps[:t]); b = ptree(q - 1 for q in ps[:t])
        return a * sY > 2 * Y * b
    assert ok(hi)
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid): hi = mid
        else: lo = mid + 1
    return lo, ps[0], ps[lo - 1]
Y = 906465; sY = sum(divisors(Y)); s = sY - Y
print("check old: initial jump, primes > (s-183)/2 =", (s - 183) // 2, "->", sat_min(Y, (s - 183) // 2))
print("new: initial jump, primes > s-183 =", s - 183, "->", sat_min(Y, s - 183))
D = 210; H = 906465
print("later jump: m > D(H-D-183)/(2H) at D=210, H=906465:", float(Fr(D * (H - D - 183), 2 * H)))
for p in (5, 7, 89, 97):
    Yp = 906465 * p; Sp = sum(divisors(Yp)); Dp = 2 * Yp - Sp
    old = (Fr(Dp * (Yp - Dp - 183), 4 * Yp)).__floor__() + 1
    new = (Fr(Dp * (Yp - Dp - 183), 2 * Yp)).__floor__() + 1
    print("raised", p, "Y_p", Yp, "D", Dp, "old rank", old, "new rank", new)
