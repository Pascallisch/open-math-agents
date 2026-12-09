"""Reduce the branch data of runge3 to the cubic field Q(j)[lam]/(g_j), solve for a, b, c and give Q0's
coordinates on 1, lam, lam^2 as rational functions of j."""
import sys, sympy as sp
from runge3 import run, K, lam
from dd_general import j
QJ = sp.QQ.frac_field(j)
def make(m):
    g = sp.Poly(81*lam**3 + 9*j*lam**2 + 9*j*lam - m, lam, domain=QJ)
    def red(kel):
        e = sp.factor(K.to_sympy(kel)); N, D = sp.fraction(sp.together(e))
        Np = sp.Poly(N, lam, domain=QJ).rem(g); Dp = sp.Poly(D, lam, domain=QJ).rem(g)
        return (Np*Dp.invert(g)).rem(g)
    def coords(p):
        cl = p.all_coeffs()[::-1] + [QJ.zero]*3
        return [sp.factor(sp.sympify(QJ.to_sympy(QJ.convert(c)) if not isinstance(c, sp.Expr) else c)) for c in cl[:3]]
    return g, red, coords
def analyse(off, hts):
    r = run(off, hts)
    g, red, coords = make(r['m'])
    al1 = red(r['alpha1']); al0 = red(r['alpha0']); y1 = red(r['y1']); y0 = red(r['y0']); mu0 = red(r['mus'][0])
    one = sp.Poly(1, lam, domain=QJ); l1 = sp.Poly(lam, lam, domain=QJ)
    M = sp.Matrix([coords(one), coords(l1), coords(y1)]).T
    sol = M.LUsolve(sp.Matrix(coords(al1)))
    a, b, c = [sp.factor(v) for v in sol]
    bp = sp.Poly(b, lam, domain=QJ); cp = sp.Poly(c, lam, domain=QJ)
    Q0 = (al0 - bp*mu0 - cp*y0).rem(g)
    return r, (a, b, c), coords(Q0)
if __name__ == "__main__":
    off = tuple(int(c) for c in sys.argv[1].split(',')); hts = tuple(int(c) for c in sys.argv[2])
    r, abc, q = analyse(off, hts)
    print("m", r['m'], "n", r['n'])
    for nm, v in zip("abc", abc): print(nm, "=", v)
    for e in range(3): print("Q0 lam^%d:" % e, q[e])
    print("check j=12:", [sp.nsimplify(v.subs(j, 12)) for v in q])
