"""Zero ratio, sub-case Z = kappa0: eliminate j between F and F2 = c3 W (Z - kappa0) - W F and look at the
Newton polygon of the eliminant in (P, Delta) for branches Delta ~ c P^s with 1/2 < s < 1."""
import sys, sympy as sp
from fractions import Fraction
from runge3j import analyse
from zeroB import kappas
from t2base import buildT2
from dd_general import P, x, j, dl
off = tuple(int(c) for c in sys.argv[1].split(',')); hts = tuple(int(c) for c in sys.argv[2])
r, (a, b, c), q = analyse(off, hts)
m, d = r['m'], r['d']
k2, k1, k0, ser = kappas(r, b, c)
k_, h_, m_, F = buildT2(off, hts)
FP = sp.Poly(F, P); c3 = sp.expand(FP.coeff_monomial(P**3))
A3 = r['A3']; B = sp.expand(F - A3*c3)
W = 3*(x - P) + d
F2 = sp.expand(-W*B - c3*W*(a*P + b*(x - P) + k2*j**2 + k1*j + k0) - c3*c*(P**2 - 3*P + j))
F2 = sp.expand(F2 * sp.ilcm(*[sp.fraction(t)[1] for t in sp.Poly(F2, P, x, j).coeffs()]))
print("deg_j F2 =", sp.Poly(F2, j).degree(), flush=True)
Fd = sp.Poly(sp.expand(F.subs(x, P + dl)), j); F2d = sp.Poly(sp.expand(F2.subs(x, P + dl)), j)
from res2 import res2
E = sp.Poly(res2(Fd, F2d, (P, dl)).as_expr(), P, dl)
print("eliminant: total degree", E.total_degree(), "terms", len(E.terms()), flush=True)
pts = {mon: co for mon, co in E.terms()}
# upper hull edges: for s in a grid of rationals and their exact breakpoints, find maximal a + s b
def maxset(sv):
    vals = {mon: mon[0] + sv*mon[1] for mon in pts}
    M = max(vals.values()); return M, [mon for mon, v in vals.items() if v == M]
# breakpoints: s where two monomials tie
cands = set()
mons = list(pts)
for i in range(len(mons)):
    for k in range(i+1, len(mons)):
        (a1, b1), (a2, b2) = mons[i], mons[k]
        if b1 != b2:
            sv = Fraction(a2 - a1, b1 - b2)
            if Fraction(0) < sv < Fraction(2): cands.add(sv)
edges = []
for sv in sorted(cands):
    M, S = maxset(sv)
    if len(S) >= 2:
        edges.append((sv, S))
for sv, S in edges:
    t = sp.Symbol('c')
    poly = sum(pts[mon]*t**mon[1] for mon in S)
    pp = sp.Poly(poly, t)
    pp = sp.Poly(sp.quo(pp, sp.Poly(t**min(mon[1] for mon in S), t)), t)
    pos = [sp.N(z, 12) for z in pp.real_roots() if z > 0] if pp.degree() > 0 else []
    poly = sp.factor(pp.as_expr())
    print("edge s = %s (Delta ~ c P^s): monomials %s, edge polynomial %s, positive roots c: %s" % (sv, S, poly, pos))
print("vertices at s=1/2+, 3/4, 1-:", [maxset(Fraction(v))[1] for v in ("51/100", "3/4", "99/100")])
