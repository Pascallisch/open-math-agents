"""Divided-difference finiteness at general early heights, terminal singleton, with the next-order variant.
Main case (deg_x r1 = n - 1, top coefficient rho(j)): positive ratio A -> -rho(j)/(2m(1+lambda)); zero ratio
A + rho/(2m) -> rho_1/18 gives F2 = rho c2/(2m) - r1 P - r0 - (rho_1/18) c2 = 0.
Degenerate case (deg_x r1 <= n - 2): A -> 0 in both regimes, so A = 0 eventually and G = r1 P + r0 = 0.
Positive ratio then forces x/P = -x r1/r0 (rational, 0 or infinite limit). Zero ratio: eliminate j between F and G."""
import sympy as sp
from dd_general import P, x, j, dl, L, masks
SHIFTS = [(2, 0), (2, 1), (10**3, 100), (10**6, 10**3), (10**15, 21600)]
def build(offsets, heights):
    k, h, m = masks(offsets, heights)
    D = x - P
    H = sp.prod((x+c)**a for c, a in zip(offsets, heights))
    S = sp.prod(sum((x+c)**i for i in range(a+1)) for c, a in zip(offsets, heights))
    W = 3*D + 9 - k
    Wt = (L-1)*W + 9*L*(L-1) + j
    return m, sp.expand(18*((L-1)*S*(Wt+W) - L*H*Wt - W*(L+D/6)))
def analyse2(offsets, heights):
    m, F = build(offsets, heights)
    FP = sp.Poly(F, P); assert FP.degree() == 2
    c2 = sp.Poly(FP.coeff_monomial(P**2), x); n = c2.degree()
    assert n == sum(heights) - 2 and c2.LC() == 2*m
    Fj = sp.expand(F.coeff(j)); F0 = sp.expand(F.subs(j, 0))
    assert sp.Poly(sp.expand(Fj + 18*x**(n+1)*(x-P)), P, x).total_degree() <= n+1
    assert sp.Poly(sp.expand(F0 - 2*m*x**n*P**2), P, x).total_degree() <= n+1
    A, B = sp.div(sp.Poly(F, x, domain=sp.QQ[P, j]), sp.Poly(c2.as_expr(), x, domain=sp.QQ[P, j]))
    assert sp.expand(A.as_expr()*c2.as_expr() + B.as_expr() - F) == 0
    Bp = sp.Poly(B.as_expr(), P); assert Bp.degree() <= 1
    r1 = sp.Poly(Bp.coeff_monomial(P), x); r0 = sp.Poly(Bp.coeff_monomial(1), x)
    assert r0.degree() <= n-1 and r1.degree() <= n-1
    if r1.degree() == n-1:
        kind = "main"
        rho = sp.expand(r1.LC()); rho1 = rho.coeff(j)
        assert sp.Poly(rho, j).degree() <= 1
        roots = sp.solve(rho, j) if rho1 != 0 else ([] if rho != 0 else ["all"])
        bad = [r for r in roots if r == "all" or (r.is_integer and r >= 12)]
        c2e = c2.as_expr()
        G = sp.expand(rho*c2e/(2*m) - r1.as_expr()*P - r0.as_expr() - sp.Rational(1, 18)*rho1*c2e)
        note = "rho=%s" % sp.factor(rho)
    else:
        kind = "next-order"
        coeffs = [sp.expand(c) for c in r1.all_coeffs()]
        common = None
        for c in coeffs:
            if c == 0: continue
            rts = set(sp.solve(c, j)) if sp.Poly(c, j).degree() >= 1 else set()
            common = rts if common is None else common & rts
        bad = [r for r in (common or set()) if r.is_integer and r >= 12]
        G = sp.expand(r1.as_expr()*P + r0.as_expr())
        note = "deg r1=%d deg r0=%d" % (r1.degree(), r0.degree())
    assert sp.Poly(G, j).degree() <= 1
    det = sp.expand(Fj*G.subs(j, 0) - G.coeff(j)*F0)
    q = sp.Poly(sp.expand(det.subs(x, P+dl)), P, dl)
    ok = None
    for P0, D0 in SHIFTS:
        cs = sp.Poly(sp.expand(q.as_expr().subs({P: P+P0, dl: dl+D0})), P, dl).coeffs()
        if all(c < 0 for c in cs) or all(c > 0 for c in cs):
            ok = (P0, D0, "<0" if cs[0] < 0 else ">0"); break
    return dict(m=m, n=n, kind=kind, bad=bad, note=note, deg=q.total_degree(), ok=ok)
