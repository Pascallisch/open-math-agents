import sys, sympy as sp, pickle
exec(open('zero_elim.py').read().split("pts = {mon")[0])
fl = sp.factor_list(E.as_expr())
print("content", fl[0])
for fac, mult in fl[1]:
    fp = sp.Poly(fac, P, dl)
    print("factor: total degree %d, %d terms, multiplicity %d, P-degree %d, Delta-degree %d" % (fp.total_degree(), len(fp.terms()), mult, fp.degree(P), fp.degree(dl)))
    if fp.total_degree() <= 3: print("   ", sp.factor(fac))
from fractions import Fraction
big = [fac for fac, mult in fl[1] if sp.Poly(fac, P, dl).total_degree() > 2][0]
G = sp.Poly(big, P, dl); pts = dict(G.terms())
def hull_edges(pts, lo=Fraction(-50), hi=Fraction(50)):
    mons = list(pts); cands = set()
    for i in range(len(mons)):
        for k in range(i+1, len(mons)):
            (a1, b1), (a2, b2) = mons[i], mons[k]
            if b1 != b2:
                sv = Fraction(a2 - a1, b1 - b2)
                if lo < sv < hi: cands.add(sv)
    out = []
    for sv in sorted(cands):
        vals = {mon: mon[0] + sv*mon[1] for mon in mons}; M = max(vals.values())
        S = [mon for mon in mons if vals[mon] == M]
        if len(S) >= 2: out.append((sv, sorted(S)))
    return out
t = sp.Symbol('c')
print("big factor: Newton polygon edges facing P, Delta -> infinity (weight 1 on P, s on Delta):")
for sv, S in hull_edges(pts):
    bmin = min(mon[1] for mon in S)
    ep = sp.factor(sum(pts[mon]*t**(mon[1]-bmin) for mon in S))
    print("  s = %s: edge polynomial %s" % (sv, ep))
# also directions with P bounded or Delta bounded: degrees
print("  P-degree", G.degree(P), "leading coefficient in P:", sp.factor(G.coeff_monomial(P**G.degree(P)) if False else sp.Poly(big, P).LC()))
print("  Delta-degree", G.degree(dl), "leading coefficient in Delta:", sp.factor(sp.Poly(big, dl).LC()))
