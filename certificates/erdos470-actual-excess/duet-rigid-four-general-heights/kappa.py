import sys, sympy as sp
from itertools import product
from dd_general import P, x, j, dl, OFFS
from dd_general2 import build
def kap(off, hts):
    m, F = build(off, hts)
    c2 = sp.Poly(sp.Poly(F, P).coeff_monomial(P**2), x); n = c2.degree()
    Fj = sp.expand(F.coeff(j)); F0 = sp.expand(F.subs(j, 0))
    A, B = sp.div(sp.Poly(F, x, domain=sp.QQ[P, j]), sp.Poly(c2.as_expr(), x, domain=sp.QQ[P, j]))
    Bp = sp.Poly(B.as_expr(), P)
    r1 = sp.Poly(Bp.coeff_monomial(P), x); r0 = sp.Poly(Bp.coeff_monomial(1), x)
    if r1.degree() == n-1:
        rho = sp.expand(r1.LC()); rho1 = rho.coeff(j); c2e = c2.as_expr()
        G = sp.expand(rho*c2e/(2*m) - r1.as_expr()*P - r0.as_expr() - sp.Rational(1, 18)*rho1*c2e); kind = "main"
    else:
        rho1 = None; G = sp.expand(r1.as_expr()*P + r0.as_expr()); kind = "next"
    det = sp.expand(Fj*G.subs(j, 0) - G.coeff(j)*F0)
    q = sp.Poly(sp.expand(det.subs(x, P+dl)), P, dl)
    degP = q.degree(P); tot = q.total_degree()
    # dominant monomial for Delta -> oo, Delta/P -> 0: maximize (a, then b) among monomials... check uniqueness
    mons = q.monoms()
    amax = max(a for a, b in mons); bmax = max(b for a, b in mons if a == amax)
    dominated = all((a < amax and a + b <= amax + bmax) or (a == amax and b <= bmax) for a, b in mons)
    kap = q.coeff_monomial(P**amax*dl**bmax)
    return kind, m, n, rho1, degP, tot, amax, bmax, dominated, kap
if __name__ == "__main__":
    H = int(sys.argv[1])
    for off in OFFS:
        for hts in product(range(1, H+1), repeat=3):
            kind, m, n, rho1, degP, tot, a, b, dom, k = kap(off, hts)
            print(off, hts, kind, "m", m, "n", n, "rho1", rho1, "degP", degP, "tot", tot, "dominant P^%d D^%d" % (a, b), dom, "coef", sp.factor(k),
                  "ratio", sp.factor(k/(rho1 if rho1 else 1)/m) if k else 0); sys.stdout.flush()
