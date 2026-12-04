"""Stage 3 of the two-dominant-power wheel (E=150): extra local conditions on h and s = sigma(h).
Uses pair_wheel.admissible (stage 1) and adds, per surviving (T(a), T(b), D):
 (R5) if 5 | M then V = 0 and 25 | D.  [s == D/(48pq) (mod 5) since 48pq s = D + 55 P1 h, and
      v5(sigma U) = V + v5(s) = 1; with I2 = 5(5pq + 11hM), 5 | M forces v5(D) + V >= 2.]
 (R2) h mod 48 = 17 (xy)^-1. For each of the 24 lifts hL of h to mod 1152 with 48 | D + 55 P1 hL:
      s mod 24 = ((D + 55 P1 hL)/48) (pq)^-1;  require d(h) | s  (sigma lemma, reviewed in erdos470-review-posca),
      and if s is odd then h is a square: hL is a square residue mod 1152 (h == 1 mod 8, h == 1 mod 3)
      and, when 5 does not divide M, h mod 5 = ((D sx sy mod 25)/5) * (11 M)^-1 mod 5 is in {1, 4}.
 A class survives if some lift survives. Pairs with no surviving class are excluded for all exponents (scope mu = p+q).
  python3 pair_wheel3.py run PMAX | control
"""
import sys
from math import gcd
import pair_wheel as w
from sympy import primerange

SQ1152 = {(k * k) % 1152 for k in range(1152) if k % 2 and k % 3}

def stage3(p, q, cls):
    P1 = (p - 1) * (q - 1); out = []
    for (ta, tb, D) in cls:
        xa, sa, sa25, xa5 = ta; yb, sb, sb25, yb5 = tb
        V = w.v5c(sa25) + w.v5c(sb25)
        M5 = (p * xa5 + q * yb5 - 1) % 5
        if M5 == 0 and not (V == 0 and D % 25 == 0): continue
        h48 = 17 * pow(xa * yb % 48, -1, 48) % 48
        h5 = None
        if M5:
            n25 = D * sa25 * sb25 % 25; assert n25 % 5 == 0
            h5 = (n25 // 5) * pow(11 * M5, -1, 5) % 5
        alive = False
        for k in range(24):
            hL = h48 + 48 * k
            num = D + 55 * P1 * hL
            if num % 48: continue
            s24 = (num // 48) * pow(p * q % 24, -1, 24) % 24
            if s24 % w_d(h48): continue
            if s24 % 2 == 1:
                if hL not in SQ1152: continue
                if h5 is not None and h5 not in (1, 4): continue
            alive = True; break
        if alive: out.append((ta, tb, D))
    return out

def w_d(h48):   # forced 2- and 3-part of sigma(h) from h mod 48 (same lemma as review_checks.forced_d)
    v8, v3 = h48 % 8, h48 % 3; e2 = 0
    if v8 != 1 or v3 == 2: e2 = 1
    if v8 % 4 == 3: e2 = 2
    if v8 == 7: e2 = 3
    return 2 ** e2 * (3 if v3 == 2 else 1)

def control():
    # The stage-3 predicates are facts about any odd h coprime to 6 and s = sigma(h): check them on true values.
    from sympy import divisor_sigma
    import random
    rnd = random.Random(3); pr = list(primerange(7, 300)); n = 0
    for _ in range(20000):
        h = 1
        for _ in range(rnd.randint(1, 5)): h *= rnd.choice(pr) ** rnd.randint(1, 4)
        s = int(divisor_sigma(h))
        assert s % w_d(h % 48) == 0
        if s % 2: assert h % 1152 in SQ1152 and (h % 5 in (0, 1, 4))
        n += 1
    # identity used for s mod 24 and h mod 5, on generic planted U = x y h with C := 48 sigma(U) - 55 U
    for _ in range(3000):
        p, q = rnd.sample(pr, 2); a, b = rnd.randint(1, 4), rnd.randint(1, 4)
        h = 1
        for _ in range(rnd.randint(1, 3)):
            r = rnd.choice(pr)
            if r not in (p, q): h *= r
        x, y = p ** a, q ** b; U = x * y * h; S = int(divisor_sigma(U)); C = 48 * S - 55 * U
        s = int(divisor_sigma(h)); P1 = (p - 1) * (q - 1); M = p * x + q * y - 1
        D = 48 * s * p * q - 55 * P1 * h
        assert 48 * p * q * s == D + 55 * P1 * h
        assert D * int(divisor_sigma(x)) * int(divisor_sigma(y)) == C * p * q + 55 * h * M
    print(f"CONTROL OK: sigma/square predicates on {n} random h; identities on 3000 planted U")

def run(PMAX):
    P = [67, 73, 107, 137] + list(primerange(151, PMAX + 1))
    tot = e1 = e3 = 0; c1 = c3 = 0
    for i, p in enumerate(P):
        for q in P[i + 1:]:
            cls, _ = w.admissible(p, q, p + q, 1); tot += 1; c1 += len(cls)
            if not cls: e1 += 1; continue
            c = stage3(p, q, cls); c3 += len(c)
            if not c: e3 += 1; print(f"EXCLUDED3 p={p} q={q} stage1_classes={len(cls)}", flush=True)
    print(f"END3 PMAX={PMAX} pairs={tot} excluded_stage1={e1} newly_excluded_stage3={e3} classes_stage1={c1} classes_after_stage3={c3}", flush=True)

if __name__ == '__main__':
    if sys.argv[1] == 'control': control()
    else: run(int(sys.argv[2]))
