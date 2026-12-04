"""Residue wheel for two strongly dominant prime powers, unbounded exponents.

Equation A sigma(U) = B U + C (E=150 witness: A, B, C = 48, 55, 25), U = x y h, x = p^a, y = q^b, gcd(h, pq) = 1.
SCOPE(mu): a, b >= 1 arbitrary (unbounded), mu * h <= min(x, y), x y > C (p-1)(q-1), A sigma(h) < B h
(unitary deficiency of h; automatic for a witness, see ../erdos470-pair-posca/NOTE.md).

Exact identities (s = sigma(h), M = p x + q y - 1, P1 = (p-1)(q-1), D = A s p q - B P1 h):
  (I1)  D x y = A s M + C P1
  (I2)  D sigma(x) sigma(y) = C p q + B h M
Bound: A s < B h <= B min(x,y)/mu  =>  0 < D < B (p+q)/mu + C P1/(x y) < B (p+q)/mu + 1.
Congruences: (G1) D x y == C P1 (mod A);  (G2) D sigma(x) sigma(y) == C p q (mod B).
E=150 extras (C=25, B=55):  (I2) = 5 (5 p q + 11 h M), and v5(sigma U) = 1, gcd(h, 5) = 1, so with
V = v5(sigma x) + v5(sigma y):  V <= 1;  if 5 does not divide M then v5(D) + V = 1;  else v5(D) >= 1 (and V <= 1).
11 does not divide sigma(x) sigma(y) follows from (G2).
All conditions depend on a only through T(a) = (x mod A, sigma(x) mod B, sigma(x) mod 25, x mod 5), which is purely
periodic in a; a and b vary independently, so a pair (p,q) is excluded for ALL exponents iff no
(T(a), T(b), D) with 1 <= D <= Dmax passes.
"""
import sys
from math import gcd, lcm

def v5c(r25):  # 5-adic valuation class of a residue mod 25: 0, 1, or 2 (meaning >= 2)
    return 0 if r25 % 5 else (1 if r25 % 25 else 2)

def tuples(p, A, B):
    L = lcm(A, B, 25)
    x, s = 1, 1
    seen = {}
    out = set()
    a = 0
    while True:
        a += 1
        x = x * p % L; s = (s * p + 1) % L          # x = p^a, s = sigma(p^a) mod L
        st = (x, s)
        if st in seen: break
        seen[st] = a
        out.add((x % A, s % B, s % 25, x % 5))
    period = a - seen[st]
    assert seen[st] == 1, "purely periodic"
    return out, period

def admissible(p, q, mu_num, mu_den, A=48, B=55, C=25, e150=True, xymin=None):
    """mu = mu_num/mu_den. Returns list of passing (Ta, Tb, D)."""
    Ta, _ = tuples(p, A, B); Tb, _ = tuples(q, A, B)
    P1 = (p - 1) * (q - 1)
    # D < B(p+q)/mu + 1
    # D < B(p+q)/mu + C P1/(x y); scope default x y > C P1 makes the last term < 1
    if xymin is None:
        num = B * (p + q) * mu_den + mu_num            # D * mu_num < num
        Dmax = (num - 1) // mu_num
    else:
        Dmax = (B * (p + q) * mu_den) // mu_num + (C * P1) // xymin + 1
    res = []
    for (xa, sa, sa25, xa5) in Ta:
        for (yb, sb, sb25, yb5) in Tb:
            V = v5c(sa25) + v5c(sb25) if e150 else 0
            if e150 and V > 1: continue
            M5 = (p * xa5 + q * yb5 - 1) % 5
            for D in range(1, Dmax + 1):
                if (D * xa * yb - C * P1) % A: continue
                if (D * sa * sb - C * p * q) % B: continue
                if e150:
                    vD = 0 if D % 5 else 1
                    if M5 and vD + V != 1: continue
                    if not M5 and vD < 1: continue
                res.append(((xa, sa, sa25, xa5), (yb, sb, sb25, yb5), D))
    return res, Dmax

def control():
    # Planted U = p^a q^b h with mu*h <= min(x,y). (A, B) = a continued-fraction convergent of sigma(U)/U from
    # below-side so C = A sigma(U) - B U > 0 is small; the E=150-only 5-adic extras are switched off.
    from sympy import divisor_sigma
    from fractions import Fraction
    for (p, a, q, b, h) in [(67, 6, 73, 6, 151), (107, 5, 137, 5, 157)]:
        x, y = p ** a, q ** b; U = x * y * h; S = int(divisor_sigma(U)); sh = int(divisor_sigma(h))
        best = None
        for A in range(2, 400):
            B = A * S // U; C = A * S - B * U
            if C > 0 and A * sh < B * h and (best is None or C * (A + B) < best[2] * (best[0] + best[1])):
                best = (A, B, C)
        A, B, C = best
        mu = min(x, y) // h
        D = A * sh * p * q - B * (p - 1) * (q - 1) * h
        Ta = (x % A, int(divisor_sigma(x)) % B, int(divisor_sigma(x)) % 25, x % 5)
        Tb = (y % A, int(divisor_sigma(y)) % B, int(divisor_sigma(y)) % 25, y % 5)
        res, Dmax = admissible(p, q, mu, 1, A, B, C, e150=False, xymin=x * y)
        hit = (Ta, Tb, D) in res
        print(f"control U={p}^{a}*{q}^{b}*{h} A={A} B={B} C={C} mu={mu} D={D} Dmax={Dmax} admissible={len(res)} planted_class_present={hit}", flush=True)
        assert hit and D <= Dmax
    print("CONTROL OK")

def run(PMAX, mu_div=1):
    """All allowed p < q <= PMAX, scope mu = (p+q)/mu_div."""
    from sympy import primerange
    P = [67, 73, 107, 137] + list(primerange(151, PMAX + 1))
    tot = excl = 0; cls = 0
    for i, p in enumerate(P):
        for q in P[i + 1:]:
            r, Dm = admissible(p, q, p + q, mu_div)
            tot += 1; cls += len(r)
            if not r: excl += 1; print(f"EXCLUDED p={p} q={q} Dmax={Dm}", flush=True)
    print(f"END PMAX={PMAX} mu=(p+q)/{mu_div} pairs={tot} excluded_all_exponents={excl} surviving_classes={cls}", flush=True)

if __name__ == '__main__':
    if sys.argv[1] == 'control':
        control(); sys.exit()
    if sys.argv[1] == 'run':
        run(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 1); sys.exit()

