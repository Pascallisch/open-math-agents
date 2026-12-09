"""Uniform root localisation (removes the j-part of H1) for one class (E470-C1, proposed).  usage: h1_root.py offsets caps [T]
For every member a of the class: F_a = A T^2 + B T + C in T = W t = j + L W + 9 L (L - 1), with
A = (L-1) S - L H, B = (L-1) S W, C = W^2 ((L-1) S - L - Delta/6).
(i) A < 0 < C whenever Delta >= 2, x >= 6 and all offsets >= -2 (proved by hand in TAIL_TRANSFER.md, uniform in the
    heights), so F_a has two real T-roots of opposite sign; the terminal prime t > 0 and W > 0 pick the positive one.
(ii) With j-coefficients a_k of the model Fc(e) (|e| <= T): this script checks each a_k = M_k (L_k(w) + eps_k) with
    every monomial in the cone and every B = 0 term tail-free, |eps_k| <= Ce_k v, and M0/M1 = P/Delta.
    Then for v <= delta_h: |a1| >= (c1/2) M1, |a0| <= 2 C0 M0, so the root of smaller modulus has
    |j_s| <= 2|a0/a1| <= Cj P/Delta with Cj = 8 C0/c1, and T(j_s) > 0 once P >= Cj + 4; so j_b = j_s."""
import sys
exec(open('jr_const.py').read())   # all of jr_const (its PASS-CONST line and constants are reused)
res = []
for k, ak in enumerate((a0, a1, a2)):
    t_ = tdict(sp.Poly(ak.as_expr(), P, dl, e8, e9, h), withz=False)
    Mk, Lk, Cek, okk = analyse_poly(t_, 0)
    res.append((Mk, Lk.get(0, {}), Cek[0], okk))
    log("a%d: vertex P^%d Delta^%d ; cone and tail-free B = 0 part: %s ; L = %s ; Ce (log10) = %.2f" % (k, Mk[0], Mk[1], okk, Lk.get(0, {}), math.log10(float(Cek[0])) if Cek[0] else -1))
(M0, L0, Ce0h, ok0), (M1, L1, Ce1h, ok1), (M2, L2, Ce2h, ok2) = res
shape = (M0[0] - M1[0], M0[1] - M1[1]) == (1, -1)
c1 = minabs(L1); c2 = minabs(L2); C0h = maxabs(L0)
C0p = C0h if C0h > 0 else Fr(1)      # zero constant L0 = 0: use 1 in its place, so |a0| <= (C0 + Ce0 v) M0 <= 2 C0p M0 still holds
# delta_h: |eps1| <= c1/2, |eps2| <= c2/2 (a2 != 0: the quadratic keeps degree 2), Ce0 v <= C0p; a zero Ce imposes nothing
dh = min([Fr(1)] + ([c1/(2*Ce1h)] if Ce1h else []) + ([c2/(2*Ce2h)] if Ce2h else []) + ([C0p/Ce0h] if Ce0h else [])) if c1 > 0 and c2 > 0 else Fr(0)
Cjh = 8*C0p/c1 if c1 > 0 else None
okH = ok0 and ok1 and ok2 and shape and c1 > 0 and c2 > 0 and dh > 0 and k2 != 0
log("k2 = %s (nonzero: deg_j Zk = 2) ; d = %s (W = 3 Delta + d > 0 for Delta > |d|/3) ; c2 = min|L2| = %s ; L0 zero: %s" % (k2, d, c2, C0h == 0))
lg = lambda v_: "%.2f" % math.log10(float(v_)) if v_ else "-inf"
log("M0/M1 = P/Delta: %s ; c1 = %s ; C0 = %s ; delta_h (log10) = %s ; Cj = 8 C0/c1 = %s (log10 %s) ; |m|/9 = %s" % (shape, c1, C0h, lg(dh), float(Cjh) if Cjh else None, lg(Cjh) if Cjh else None, Fr(abs(m), 9)))
# combined constants: delta* = min(delta, delta_h); C2P, CZ were built with jr_const's delta >= delta*, so they stay valid bounds
dstar = min(delta, dh) if okH else Fr(0)
CZh = CZ.subs(Cj, sp.Rational(Cjh.numerator, Cjh.denominator)) if Cjh else None
P0h = max(float(P0), math.sqrt(4*float(C2P)*float(CZh)/float(c)), (32*float(C2P)*float(C0)/float(c)**2)**0.2, float(Cjh) + 4 + abs(d), 4806.0) if okH else None
log("combined: delta* (log10) = %s ; CZ(Cj) (log10) = %.2f ; P0* (log10) = %.2f ; K (log10) = %s" % (lg(dstar), math.log10(float(CZh)), math.log10(P0h), lg(K)) if okH else "combined: n/a")
log("PASS-H1ROOT" if okH and okAll else "FAIL-H1ROOT")
