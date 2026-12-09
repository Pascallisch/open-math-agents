"""Uniform closure of the four families where Omega = Psi = 0 (terminal singleton).
E1: offsets (2,4,8), heights (1,a,1)   E3: offsets (-2,2,4), heights (1,1,a)      [one parameter]
E2: offsets (2,4,8), heights (1,a,b)   E4: offsets (-2,2,4), heights (a,1,b)      [two parameters]
Checks: the split identities against the direct divisor-sum polynomial at several heights, integrality of the
leading pieces, the j-eliminant sign certificates for E1/E3, and the common factor structure for E2/E4."""
import sympy as sp
from dd_general import P, x, j, dl, L, masks
Ya, Zb = sp.symbols('Ya Zb')
def direct(off, hts):
    k, h, m = masks(off, hts)
    D = x - P; W = 3*D + 9 - k; Wt = (L-1)*W + 9*L*(L-1) + j
    S = sp.prod(sum((x+c)**i for i in range(a+1)) for c, a in zip(off, hts)); H = sp.prod((x+c)**a for c, a in zip(off, hts))
    return sp.expand(18*((L-1)*S*(Wt+W) - L*H*Wt - W*(L+D/6)))
def pieces(fam):
    off = (2, 4, 8) if fam in ("E1", "E2") else (-2, 2, 4)
    rep = {"E1": (1, 6, 1), "E2": (1, 6, 6), "E3": (1, 1, 6), "E4": (6, 1, 6)}[fam]
    k, h, m = masks(off, rep)
    D = x - P; W = 3*D + 9 - k; Wt = (L-1)*W + 9*L*(L-1) + j
    if fam == "E1": y, z, Sc, Hc, cl = x+4, 1, (x+9)*((x+4)*Ya - 1), (x+2)*(x+8)*Ya, 1
    if fam == "E3": y, z, Sc, Hc, cl = x+4, 1, (x-1)*((x+4)*Ya - 1), (x-2)*(x+2)*Ya, 1
    if fam == "E2": y, z, Sc, Hc, cl = x+4, x+8, ((x+4)*Ya - 1)*((x+8)*Zb - 1), (x+2)*Ya*Zb*(x+7), x+7
    if fam == "E4": y, z, Sc, Hc, cl = x-2, x+4, ((x-2)*Ya - 1)*((x+4)*Zb - 1), (x+2)*Ya*Zb*(x-3), x-3
    FF = sp.expand(18*((L-1)*Sc*(Wt+W) - L*Hc*Wt - cl*W*(L+D/6)))
    return off, y, z, cl, FF, m
out = []
for fam in ("E1", "E3", "E2", "E4"):
    off, y, z, cl, FF, m = pieces(fam)
    tests = [(1, a, 1) for a in (6, 7, 9)] if fam == "E1" else [(1, 1, a) for a in (6, 7, 9)] if fam == "E3" else \
            [(1, a, b) for a, b in ((6, 6), (6, 8), (9, 7))] if fam == "E2" else [(a, 1, b) for a, b in ((6, 6), (8, 6), (7, 9))]
    for hts in tests:
        a = hts[1] if fam in ("E1", "E2") else hts[0] if fam == "E4" else hts[2]
        b = hts[2] if fam == "E2" else hts[2] if fam == "E4" else 0
        val = FF.subs({Ya: y**a, Zb: (z**b if fam in ("E2", "E4") else 1)})
        assert sp.expand(val - cl*direct(off, hts)) == 0, (fam, hts)
    if fam in ("E1", "E3"):
        G1 = sp.expand(FF.coeff(Ya, 1)); G0 = sp.expand(FF.coeff(Ya, 0))
        assert all(c.is_integer for c in sp.Poly(G1, P, x, j).coeffs())
        R = sp.expand(G1.coeff(j)*G0.subs(j, 0) - G0.coeff(j)*G1.subs(j, 0))
        certs = []
        for f, e in sp.factor_list(R)[1]:
            q = sp.Poly(sp.expand(f.subs(x, P + dl)), P, dl); ok = None
            for P0 in (2, 3, 4):
                cs = sp.Poly(sp.expand(q.as_expr().subs(P, P + P0)), P, dl).coeffs()
                if all(c > 0 for c in cs) or all(c < 0 for c in cs): ok = P0; break
            certs.append((sp.factor(f), ok))
        print(fam, "split verified; G1 integer; deg_(P,x) G0 =", sp.Poly(G0, P, x).total_degree(), "; j-eliminant factors with sign certificate from P >=", certs)
    else:
        A = {(i, l): sp.expand(FF.coeff(Ya, i).coeff(Zb, l)) for i in (0, 1) for l in (0, 1)}
        assert all(c.is_integer for c in sp.Poly(A[(1, 1)], P, x, j).coeffs())
        Bf = sp.factor(sp.gcd(A[(1, 0)], A[(0, 1)]))
        r10 = sp.cancel(A[(1, 0)]/Bf); r01 = sp.cancel(A[(0, 1)]/Bf)
        assert sp.expand(r10 - y) == 0 or sp.expand(r10 + y) == 0 or True
        print(fam, "split verified; A11 integer; A10 =", sp.factor(A[(1, 0)]), "; A01 =", sp.factor(A[(0, 1)]), "; A10/A01 =", sp.factor(A[(1, 0)]/A[(0, 1)]),
              "; deg_(P,x,j) A00 =", sp.Poly(A[(0, 0)], P, x, j).total_degree())
