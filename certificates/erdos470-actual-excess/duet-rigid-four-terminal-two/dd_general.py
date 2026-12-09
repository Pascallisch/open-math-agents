"""Divided-difference finiteness at general early heights, terminal singleton (e = 1, beta = 0)."""
import sys
import sympy as sp
from itertools import product
P, x, j, dl = sp.symbols('P x j delta')
L = P/3
def masks(offsets, heights):
    I1 = [1 if a >= 2 else 0 for a in heights]; I2 = [1 if a >= 3 else 0 for a in heights]
    k = 3 + sum(i - c for i, c in zip(I1, offsets))
    h = 1 + 2*sum(i - c for i, c in zip(I1, offsets)) + sum(c*c - 2*c*i + i2 for c, i, i2 in zip(offsets, I1, I2))
    return k, h, 3*h - k*k
def analyse(offsets, heights, verbose=False):
    k, h, m = masks(offsets, heights)
    D = x - P
    H = sp.prod((x+c)**a for c, a in zip(offsets, heights))
    S = sp.prod(sum((x+c)**i for i in range(a+1)) for c, a in zip(offsets, heights))
    W = 3*D + 9 - k
    Wt = (L-1)*W + 9*L*(L-1) + j
    F = sp.expand(18*((L-1)*S*(Wt+W) - L*H*Wt - W*(L+D/6)))
    FP = sp.Poly(F, P)
    assert FP.degree() == 2
    c2 = sp.Poly(FP.coeff_monomial(P**2), x)
    n = c2.degree(); assert n == sum(heights) - 2 and c2.LC() == 2*m, (n, c2.LC(), m)
    # leading-term checks used in the zero-ratio limit
    Fj = sp.expand(F.coeff(j)); F0 = sp.expand(F.subs(j, 0))
    assert sp.Poly(sp.expand(Fj + 18*x**(n+1)*(x-P)), P, x).total_degree() <= n+1
    assert sp.Poly(sp.expand(F0 - 2*m*x**n*P**2), P, x).total_degree() <= n+1
    # Euclidean division in x over Q[P, j]
    Fx = sp.Poly(F, x, domain=sp.QQ[P, j])
    A, B = sp.div(Fx, sp.Poly(c2.as_expr(), x, domain=sp.QQ[P, j]))
    assert sp.expand(A.as_expr()*c2.as_expr() + B.as_expr() - F) == 0
    Bp = sp.Poly(B.as_expr(), P)
    assert Bp.degree() <= 1
    r1 = sp.Poly(Bp.coeff_monomial(P), x); r0 = sp.Poly(Bp.coeff_monomial(1), x)
    assert r1.degree() <= n-1 and r0.degree() <= n-1
    rho = sp.expand(r1.coeff_monomial(x**(n-1)))
    rho1 = rho.coeff(j); assert rho1 != 0
    rho_root = sp.solve(rho, j)[0]
    integer_root = rho_root.is_integer and rho_root >= 12
    # zero-ratio second equation
    c2e = c2.as_expr()
    F2 = sp.expand(rho*c2e/(2*m) - r1.as_expr()*P - r0.as_expr() - sp.Rational(1, 18)*rho1*c2e)
    det = sp.expand(F.coeff(j)*F2.subs(j, 0) - F2.coeff(j)*F.subs(j, 0))
    q = sp.Poly(sp.expand(det.subs(x, P+dl)), P, dl)
    lead_sign = None
    shifted = sp.Poly(sp.expand(q.as_expr().subs(P, P+2)), P, dl)
    cs = shifted.coeffs()
    allpos = all(c > 0 for c in cs); allneg = all(c < 0 for c in cs)
    return dict(k=k, h=h, m=m, n=n, rho=rho, rho_root=rho_root, int_root=integer_root, det=q, allpos=allpos,
                allneg=allneg, ncoef=len(cs), npos=sum(1 for c in cs if c > 0), deg=q.total_degree(), c2=c2.as_expr())
OFFS = [(2, 4, 8), (-2, 2, 4), (-2, 2, 8), (-2, 4, 8)]
if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "single"
    HTS = [(1,1,1)] + ([(2,1,1),(1,2,1),(1,1,2)] if which == "single" else [hh for hh in product((1,2,3), repeat=3) if hh != (1,1,1)])
    for off in OFFS:
        for hts in HTS:
            r = analyse(off, hts)
            print(off, hts, "m=%d n=%d rho root=%s (integer>=12: %s) det deg %d, coefficients after P->P+2: %d, positive %d, all>0 %s all<0 %s"
                  % (r["m"], r["n"], r["rho_root"], r["int_root"], r["deg"], r["ncoef"], r["npos"], r["allpos"], r["allneg"]))
            sys.stdout.flush()
