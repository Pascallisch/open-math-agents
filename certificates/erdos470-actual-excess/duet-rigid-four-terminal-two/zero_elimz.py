"""Zero ratio, Z = z with z symbolic: eliminant E(P, Delta; z) = Res_j(F, F2_z); Newton polygon in (P, Delta) with
coefficients in Q[z]. Reports every edge with its edge polynomial (in c, Delta ~ c P^s) and the z-dependence."""
import sys, sympy as sp
from fractions import Fraction
from runge3j import analyse
from zeroB import kappas
from t2base import buildT2
from dd_general import P, x, j, dl
off = tuple(int(c) for c in sys.argv[1].split(',')); hts = tuple(int(c) for c in sys.argv[2])
z = sp.Symbol('z')
r, (a, b, c), q = analyse(off, hts)
m, d = r['m'], r['d']
k2, k1, k0, ser = kappas(r, b, c)
print("kappa0 =", k0, flush=True)
k_, h_, m_, F = buildT2(off, hts)
FP = sp.Poly(F, P); c3 = sp.expand(FP.coeff_monomial(P**3))
A3 = r['A3']; B = sp.expand(F - A3*c3)
W = 3*(x - P) + d
F2 = sp.expand(-W*B - c3*W*(a*P + b*(x - P) + k2*j**2 + k1*j + z) - c3*c*(P**2 - 3*P + j))
den = sp.ilcm(*[sp.fraction(t)[1] for t in sp.Poly(F2, P, x, j, z).coeffs()])
F2 = sp.expand(F2*den)
Fd = sp.Poly(sp.expand(F.subs(x, P + dl)), j); F2d = sp.Poly(sp.expand(F2.subs(x, P + dl)), j)
E = sp.Poly(sp.expand(sp.resultant(Fd, F2d)), P, dl)
print("eliminant: total degree", E.total_degree(), "terms", len(E.terms()), flush=True)
pts = {mon: sp.factor(co) for mon, co in E.terms()}
def maxset(sv):
    vals = {mon: mon[0] + sv*mon[1] for mon in pts}
    M = max(vals.values()); return M, [mon for mon, v in vals.items() if v == M]
cands = set(); mons = list(pts)
for i in range(len(mons)):
    for k in range(i+1, len(mons)):
        (a1, b1), (a2, b2) = mons[i], mons[k]
        if b1 != b2:
            sv = Fraction(a2 - a1, b1 - b2)
            if Fraction(0) < sv < Fraction(3): cands.add(sv)
t = sp.Symbol('c')
for sv in sorted(cands):
    M, S = maxset(sv)
    if len(S) >= 2:
        poly = sp.expand(sum(pts[mon]*t**mon[1] for mon in S))
        lo = min(mon[1] for mon in S)
        poly = sp.cancel(poly/t**lo)
        print("edge s = %s: monomials %s" % (sv, sorted(S)))
        print("   edge polynomial:", sp.factor(poly), flush=True)
print("vertex coefficient(s) at s=1/2 - eps:", [(mon, pts[mon]) for mon in maxset(Fraction(49, 100))[1]])
print("vertex coefficient(s) at s=1/2 + eps:", [(mon, pts[mon]) for mon in maxset(Fraction(51, 100))[1]])
