"""Compare the Newton edges (slopes 0 < s < 2, Delta ~ P^s) of E = Res_j(F, Zfun) for the vector and for the
cap-K model 18 x^K G_K, after multiplying each by the other's x- or H-factor so that both are comparable.
mode 'k0': Zfun at z = kappa0; mode 'z': z symbolic (edge polynomials compared in Q(z)[c]).
usage: e_hull.py offsets heights K mode"""
import sys, sympy as sp
from fractions import Fraction
exec(open('e_depth.py').read().split("def first_diff")[0].replace("Ks = [int(k_) for k_ in sys.argv[3].split(',')]", "Ks = [int(sys.argv[3])]"))
mode = sys.argv[4]
zs = sp.Symbol('z')
if mode == 'z':
    Zf = sp.expand(Zf + W*(k0 - zs))
def elimz(F):
    return sp.Poly(sp.expand(sp.resultant(sp.Poly(F.subs(x, P + dl), j), sp.Poly(Zf.subs(x, P + dl), j)).as_expr()), P, dl)
K = Ks[0]
Xp = P + dl
Hx = sp.prod((Xp + c_)**a_ for c_, a_ in zip(off, hts))
Ev = sp.Poly(sp.expand(elimz(buildT2(off, hts)[3]).as_expr()*Xp**(K*dz)), P, dl)
Em = sp.Poly(sp.expand(elimz(model(K)).as_expr()*Hx**dz), P, dl)
cs = sp.Symbol('c')
def edges(E):
    pts = dict(E.terms())
    cands = set()
    mons = list(pts)
    for i in range(len(mons)):
        for k in range(i+1, len(mons)):
            (a1, b1), (a2, b2) = mons[i], mons[k]
            if b1 != b2:
                sv = Fraction(a2 - a1, b1 - b2)
                if Fraction(0) < sv < Fraction(2): cands.add(sv)
    out = []
    for sv in sorted(cands):
        vals = {mon: mon[0] + sv*mon[1] for mon in pts}
        M = max(vals.values()); S = [mon for mon, v in vals.items() if v == M]
        if len(S) >= 2:
            poly = sp.expand(sum(pts[mon]*cs**(mon[1] - min(mm[1] for mm in S)) for mon in S))
            lc = sp.Poly(poly, cs).LC()
            out.append((sv, tuple(sorted(S)), sp.expand(poly/lc)))
    return out
ev_, em_ = edges(Ev), edges(Em)
print("vector edges:", [(str(s_), len(S)) for s_, S, p_ in ev_])
print("model  edges:", [(str(s_), len(S)) for s_, S, p_ in em_])
same = len(ev_) == len(em_) and all(a[0] == b[0] and a[1] == b[1] and sp.simplify(a[2] - b[2]) == 0 for a, b in zip(ev_, em_))
print("identical edges and normalised edge polynomials:", same)
