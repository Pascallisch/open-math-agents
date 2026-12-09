"""Joint-regime boundedness of Z (E470-C1). For one (offsets, heights) vector:
E(z; P, Delta) = Res_j(F, F2_z) is quadratic in z, and its z-roots are Z at the j-roots of F.
Region R: u = Delta^2/P >= 1/1201, v = Delta/P -> 0.
Checks: (i) a unique monomial M of E is the weight-s maximum for every s in (1/2, 1);
(ii) every monomial P^(a+p) Delta^(b+q) satisfies p + q/2 <= 0 and p + q <= 0, so E/M = u^(p+q) v^(-2p-q);
(iii) the limit L_u(z) = sum over monomials with -2p-q = 0 of coef * u^(p+q) (a polynomial in z and 1/u);
(iv) its z^2 coefficient has no zero for 0 < 1/u <= 1201, so all roots of E are bounded on R."""
import sys, time, sympy as sp
from fractions import Fraction
from runge3j import analyse
from zeroB import kappas
from t2base import buildT2
from dd_general import P, x, j, dl
from res2 import res2
off = tuple(int(c) for c in sys.argv[1].split(',')); hts = tuple(int(c) for c in sys.argv[2])
T0 = time.time()
def log(*a): print(*a, "[%.0fs]" % (time.time() - T0), flush=True)
z, w = sp.symbols('z w')   # w = 1/u
r, (a, b, c), q = analyse(off, hts)
m, d = r['m'], r['d']
k2, k1, k0, ser = kappas(r, b, c)
log("vector", off, hts, "m =", m, "d =", d, "kappa0 =", k0)
k_, h_, m_, F = buildT2(off, hts)
FP = sp.Poly(F, P); c3 = sp.expand(FP.coeff_monomial(P**3))
A3 = r['A3']; B = sp.expand(F - A3*c3)
W = 3*(x - P) + d
F2 = sp.expand(-W*B - c3*W*(a*P + b*(x - P) + k2*j**2 + k1*j + z) - c3*c*(P**2 - 3*P + j))
den = sp.ilcm(*[sp.fraction(t)[1] for t in sp.Poly(F2, P, x, j, z).coeffs()])
F2 = sp.expand(F2*den)
Fd = sp.Poly(sp.expand(F.subs(x, P + dl)), j); F2d = sp.Poly(sp.expand(F2.subs(x, P + dl)), j)
log("deg_j F =", Fd.degree(), " deg_j F2 =", F2d.degree(), " c3 =", sp.factor(c3))
log("lc_j F =", sp.factor(Fd.LC()), " lc_j F2 =", sp.factor(F2d.LC()))
E = sp.Poly(res2(Fd, F2d, (P, dl, z)).as_expr(), P, dl)
pts = {mon: sp.expand(co) for mon, co in E.terms()}
log("E: z-degree", sp.Poly(E.as_expr(), z).degree(), "monomials", len(pts))

WMAX = 1201
def lim(poly):
    """poly: sp.Poly in (P, dl) with coefficients possibly in z. Returns (M, L(w), ok) where M is the unique
    weight-s maximum on (1/2,1), every monomial lies in the cone, and L = sum of coef*w^(-(p+q)) over -2p-q = 0."""
    pts = {mon: sp.expand(co) for mon, co in poly.terms()}
    M = max(pts, key=lambda mon: mon[0] + Fraction(3, 4)*mon[1]); ok = True; L = 0
    for mon, co in pts.items():
        p_, q_ = mon[0] - M[0], mon[1] - M[1]
        if mon == M: L += co; continue
        if not (p_ + Fraction(q_, 2) <= 0 and p_ + q_ <= 0) or (2*p_ + q_ == 0 and p_ + q_ == 0): ok = False
        if -2*p_ - q_ == 0: L += co*w**(-(p_ + q_))
    return M, sp.expand(L), ok
def nonvanishing(Lw):
    """Lw polynomial in w (rational coefficients): no zero on [0, WMAX]."""
    pw = sp.Poly(Lw, w)
    if pw.is_zero: return False
    return pw.eval(0) != 0 and not [t for t in pw.real_roots() if 0 < t <= WMAX]
def expo(p_, q_):   # |P^p Delta^q| <= C P^max(p+q/2, p+q) on sqrt(P/1201) <= Delta <= P
    return max(Fraction(p_) + Fraction(q_, 2), Fraction(p_ + q_))
# C5: leading j-coefficient of F and the z-coefficient of F2 do not vanish on R
f2 = Fd.LC(); kz = sp.expand(sp.diff(F2d.as_expr(), z))
okC5a = not sp.Poly(kz, j).degree() > 0
Mf, Lf2, okf = lim(sp.Poly(f2, P, dl)); Mk, Lk, okk = lim(sp.Poly(kz, P, dl))
okC5 = okC5a and okf and okk and nonvanishing(Lf2) and nonvanishing(Lk)
log("C5 lc_j F and z-coefficient of F2 nonzero on R:", okC5, "(limits", sp.factor(Lf2), ",", sp.factor(Lk), ")")
# identity e2 = lc_j(F)^2 * kz^2
Ez = sp.Poly(E.as_expr(), z)
e2 = sp.expand(Ez.coeff_monomial(z**2)); okId = sp.expand(e2 - f2**2*kz**2) == 0
log("identity e2 = lc_j(F)^2 (z-coefficient of F2)^2:", okId)
# C1, C2
M, L, okC1 = lim(E)
log("C1 vertex M = P^%d Delta^%d, cone:" % M, okC1)
Lz = sp.Poly(L, z)
l2, l1, l0 = [Lz.coeff_monomial(z**i) for i in (2, 1, 0)]
okC2 = l2 == 0 and nonvanishing(l1)
rlim = sp.factor(-l0/l1)
log("C2 limit L = l1(w) z + l0(w), l1 nonzero on 0..1201:", okC2, "; bounded root limit r(w) =", rlim)
# C3: growth of the escaping root, |r2| >= c P^g
g = min(min(-(Fraction(mon[0]-M[0]) + Fraction(mon[1]-M[1], 2)), -(mon[0]-M[0] + mon[1]-M[1])) for mon in sp.Poly(e2, P, dl).monoms())
# C4: crude growth of Z on our branch, |j| <= C P/Delta
Zp = sp.Poly(sp.expand((r['A3'] - a*P - b*(x - P) - k2*j**2 - k1*j).subs(x, P + dl)), P, dl, j)
cYn = sp.Poly(sp.expand((c*(P**2 - 3*P + j)).subs(x, P + dl)), P, dl, j)
eZ = max([expo(al + ga, be - ga) for (al, be, ga) in Zp.monoms()] + [expo(al + ga, be - ga - 1) for (al, be, ga) in cYn.monoms()])
okC34 = g > eZ
log("C3/C4 escaping root grows at least like P^%s, Z on our branch at most like P^%s:" % (g, eZ), okC34)
# explicit bound for the bounded root's limit on [0, 1201]
rw = sp.Poly(sp.numer(sp.together(rlim)), w); dw = sp.Poly(sp.denom(sp.together(rlim)), w)
if dw.degree() == 0 and rw.degree() <= 1:
    vals = [rlim.subs(w, 0), rlim.subs(w, WMAX)]
    log("  r(w) is affine: r(0) = %s = kappa0: %s ; r(1201) = %s" % (vals[0], sp.simplify(vals[0] - k0) == 0, sp.N(vals[1], 12)))
okAll = okC1 and okC2 and okC34 and okC5 and okId and sp.simplify(rlim.subs(w, 0) - k0) == 0
log("PASS-JR" if okAll else "FAIL-JR")
