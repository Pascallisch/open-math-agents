"""Next-order variant for the cases where rho (top x-coefficient of r1) vanishes identically.
Positive ratio: A -> 0 so A = 0 eventually, hence r1 P + r0 = 0 and x/P = -x r1/r0 has a rational, 0 or infinite
limit, contradicting an irrational 1 + lambda. Needs r1(., j) not identically zero for integer j >= 12.
Zero ratio: A -> 0 again (j/P -> 0), so F = 0 and G := r1 P + r0 = 0, both linear in j; eliminate j and certify sign."""
import sys, time
import sympy as sp
from dd_general import P, x, j, dl, L, masks
CASES = [((2, 4, 8), (1, 5, 1)), ((2, 4, 8), (1, 5, 5)), ((-2, 2, 4), (1, 1, 5)), ((-2, 2, 4), (5, 1, 5))]
if len(sys.argv) > 1: CASES = [CASES[int(sys.argv[1])]]
SHIFTS = [(2, 0), (2, 1), (10**3, 100), (10**6, 10**3), (10**15, 21600)]
for offsets, heights in CASES:
    t0 = time.time()
    k, h, m = masks(offsets, heights)
    D = x - P
    H = sp.prod((x+c)**a for c, a in zip(offsets, heights))
    S = sp.prod(sum((x+c)**i for i in range(a+1)) for c, a in zip(offsets, heights))
    W = 3*D + 9 - k
    Wt = (L-1)*W + 9*L*(L-1) + j
    F = sp.expand(18*((L-1)*S*(Wt+W) - L*H*Wt - W*(L+D/6)))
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
    d1, d0 = r1.degree(), r0.degree()
    assert d1 <= n-2, "not degenerate"
    # positive ratio: r1(., j) must not vanish identically at any integer j >= 12
    coeffs = [sp.expand(c) for c in r1.all_coeffs()]
    common = None
    for c in coeffs:
        rts = set(sp.solve(c, j)) if sp.Poly(c, j).degree() >= 1 else (set() if c != 0 else None)
        if rts is None: continue
        common = rts if common is None else common & rts
    bad_j = [r for r in (common or set()) if r.is_integer and r >= 12]
    # degree in j of the r1 coefficients (expected <= 1)
    jdeg = max(sp.Poly(c, j).degree() for c in coeffs + [sp.expand(c) for c in r0.all_coeffs()])
    # zero ratio: eliminate j between F and G = r1 P + r0
    G = sp.expand(r1.as_expr()*P + r0.as_expr())
    assert sp.Poly(G, j).degree() <= 1
    det = sp.expand(Fj*G.subs(j, 0) - G.coeff(j)*F0)
    q = sp.Poly(sp.expand(det.subs(x, P+dl)), P, dl)
    ok = None
    for P0, D0 in SHIFTS:
        cs = sp.Poly(sp.expand(q.as_expr().subs({P: P+P0, dl: dl+D0})), P, dl).coeffs()
        if all(c < 0 for c in cs) or all(c > 0 for c in cs):
            ok = (P0, D0, "<0" if cs[0] < 0 else ">0"); break
    print("%-12s %s m=%d n=%d deg r1=%d deg r0=%d j-degree %d; integer j>=12 killing r1: %s; det degree %d, sign-certificate %s (%.0f s)"
          % (offsets, heights, m, n, d1, d0, jdeg, bad_j, q.total_degree(), ok, time.time()-t0))
    if ok is None:
        top = sp.Poly(q.as_expr(), P, dl)
        print("   leading monomials:", sorted(top.terms(), key=lambda t: -sum(t[0]))[:6])
    sys.stdout.flush()
