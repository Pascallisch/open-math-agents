"""Class-uniform joint-regime check (E470-C1): jr_bound's checks C1-C5 on the cap-7 model with the tail terms
e8 x^-8, e9 x^-9 (sigma) and h x^-9 (the 1/H term) as free symbols (model_cert_fast.py's model).
Additional requirements: the limit L, the limits in C5 and the vertex M do not involve e8, e9, h; every
monomial whose coefficient involves them lies in the cone strictly (it then only enters the O(v) error);
and C3's decay is taken over all monomials of e2, tail included.  usage: jr_model.py offsets caps"""
import sys, time, sympy as sp
from fractions import Fraction
src = open('model_cert_fast.py').read().split("def check_E")[0]
src = src.replace("xs = sum(sig.coeff(u, i)*x**(Mx - i) for i in range(8)) + e8*x**(Mx - 8)",
                  "xs = sum(sig.coeff(u, i)*x**(Mx - i) for i in range(8)) + e8*x**(Mx - 8) + e9*x**(Mx - 9)")
src = src.replace("N = 9; Mx = 9", "N = 9; Mx = 9")
src = "\n".join(l for l in src.splitlines() if not l.startswith(('print("F: tail', 'dep = ', 'top = ')))
exec(src)
T0 = time.time()
def log(*a_): print(*a_, "[%.0fs]" % (time.time() - T0), flush=True)
w = sp.Symbol('w'); z = zs; TAIL = {e8, e9, h}
F = Fc
FP = sp.Poly(F, P); c3 = sp.expand(FP.coeff_monomial(P**3))
assert not c3.has(j), "c3 depends on j"
W_ = 3*(x - P) + d
B_ = sp.expand(F - A3*c3)
F2 = sp.expand(-W_*B_ - c3*W_*(aa*P + bb*(x - P) + k2*j**2 + k1*j + z) - c3*cc*(P**2 - 3*P + j))
den = sp.ilcm(*[sp.fraction(t)[1] for t in sp.Poly(F2, P, x, j, z, e8, e9, h).coeffs()])
F2 = sp.expand(F2*den)
gens = (P, dl, j, e8, e9, h, z)
Fa = sp.Poly(sp.expand(F.subs(x, P + dl)), *gens); Za = sp.Poly(sp.expand(F2.subs(x, P + dl)), *gens)
def jc(Pl, k):
    return sp.Poly(sum(co*sp.prod([g**ee for g, ee in zip(gens, mon) if g != j]) for mon, co in Pl.terms() if mon[2] == k) or 0, P, dl, e8, e9, h, z)
a0, a1, a2 = (jc(Fa, k) for k in range(3)); b0, b1, b2 = (jc(Za, k) for k in range(3))
assert Fa.degree(j) == 2 and Za.degree(j) == 2
T0_ = {e8: 0, e9: 0, h: 0}
def tf(pl): return sp.Poly(pl.as_expr().subs(T0_), P, dl, z)
A0, A1_, A2, B0, B1, B2 = (tf(t) for t in (a0, a1, a2, b0, b1, b2))
# E with the tail set to zero; the tail's monomials of E are model_cert_fast check (2): strictly below the model's
# upper hull at every slope 1/2 <= s <= 1, i.e. p + q/2 < 0 and p + q < 0 relative to M, so they are O(v).
E = sp.Poly(((A2*B0 - A0*B2)**2 - (A2*B1 - A1_*B2)*(A1_*B0 - A0*B1)).as_expr(), P, dl)
log("class", off, caps, "kappa0 =", k0, "; E monomials", len(E.terms()))
WMAX = 1201
def lim(poly):
    pts = {mon: sp.expand(co) for mon, co in poly.terms()}
    base = {mon: co for mon, co in pts.items() if sp.expand(co.subs({e8: 0, e9: 0, h: 0})) != 0}
    M = max(base, key=lambda mon: mon[0] + Fraction(3, 4)*mon[1]); ok = True; L = 0
    for mon, co in pts.items():
        p_, q_ = mon[0] - M[0], mon[1] - M[1]
        tail = sp.expand(co - co.subs({e8: 0, e9: 0, h: 0})) != 0
        if mon == M: L += co; ok &= not tail; continue
        if not (p_ + Fraction(q_, 2) <= 0 and p_ + q_ <= 0) or (2*p_ + q_ == 0 and p_ + q_ == 0): ok = False
        if -2*p_ - q_ == 0:
            L += co*w**(-(p_ + q_))
            if tail: ok = False      # tail must lie strictly inside (only in the O(v) error)
    return M, sp.expand(L), ok
def nonvanishing(Lw):
    if sp.sympify(Lw).free_symbols - {w}: return False
    pw = sp.Poly(Lw, w)
    return (not pw.is_zero) and pw.eval(0) != 0 and not [t for t in pw.real_roots() if 0 < t <= WMAX]
def expo(p_, q_): return max(Fraction(p_) + Fraction(q_, 2), Fraction(p_ + q_))
f2 = a2.as_expr(); kz = sp.expand(sp.diff(Za.as_expr(), z))
okC5a = Za.as_expr().diff(z).has(j) is False
Mf, Lf2, okf = lim(sp.Poly(f2, P, dl)); Mk, Lk, okk = lim(sp.Poly(kz, P, dl))
okC5 = okC5a and okf and okk and nonvanishing(Lf2) and nonvanishing(Lk)
log("C5 lc_j F and z-coefficient of F2 nonzero on R (tail-free limits):", okC5, "limits", sp.factor(Lf2), ",", sp.factor(Lk))
Ez = sp.Poly(E.as_expr(), z); e20 = sp.expand(Ez.coeff_monomial(z**2))
okId = sp.expand(e20 - (f2**2*kz**2).subs(T0_)) == 0
e2 = sp.expand(f2**2*kz**2)   # with the tail: the z^2 coefficient of the full E (Step 1 identity)
log("identity e2 = lc_j(F)^2 (z-coefficient of F2)^2:", okId)
M, L, okC1 = lim(E)
log("C1 vertex M = P^%d Delta^%d tail-free, cone (tail strictly inside):" % M, okC1)
Lz = sp.Poly(L, z); l2, l1, l0 = [Lz.coeff_monomial(z**i) for i in (2, 1, 0)]
okC2 = l2 == 0 and nonvanishing(l1) and not (sp.sympify(l0).free_symbols - {w})
rlim = sp.factor(-l0/l1)
log("C2 limit L = l1(w) z + l0(w), tail-free, l1 nonzero on 0..1201:", okC2, "; bounded root limit r(w) =", rlim)
g = min(min(-(Fraction(mon[0]-M[0]) + Fraction(mon[1]-M[1], 2)), -(mon[0]-M[0] + mon[1]-M[1])) for mon in sp.Poly(e2, P, dl).monoms())
Zp = sp.Poly(sp.expand((A3 - aa*P - bb*(x - P) - k2*j**2 - k1*j).subs(x, P + dl)), P, dl, j)
cYn = sp.Poly(sp.expand((cc*(P**2 - 3*P + j)).subs(x, P + dl)), P, dl, j)
eZ = max([expo(al + ga, be - ga) for (al, be, ga) in Zp.monoms()] + [expo(al + ga, be - ga - 1) for (al, be, ga) in cYn.monoms()])
okC34 = g > eZ
log("C3/C4 escaping root grows at least like P^%s (tail included), Z on our branch at most like P^%s:" % (g, eZ), okC34)
r0 = sp.simplify(rlim.subs(w, 0) - k0) == 0
log("  r(0) = kappa0:", r0, "; r(1201) =", sp.N(rlim.subs(w, WMAX), 12))
log("PASS-JRM" if (okC1 and okC2 and okC34 and okC5 and okId and r0) else "FAIL-JRM")
