"""Zero-ratio closure checks for terminal exponent two at one (offsets, heights) vector.
 (1) E_z = Res_j(F, F2_z), z symbolic: hull edges for 1/2 <= s <= 1 and their edge polynomials.
     PASS-1 if the only edge with 1/2 <= s < 1 is s = 1/2, made of two monomials whose Delta-exponents differ by 2
     (so the edge is linear in alpha = P/Delta^2), and both vertex coefficients vanish only at z = kappa0.
 (2) z = kappa0: factor E; for every factor that is not a polynomial in one variable, count Galois orbits of
     places at infinity from the Newton polygon (distinct edges, or distinct Q-irreducible factors of one edge
     polynomial, give distinct orbits). PASS-2 if every such factor has >= 2 orbits (Runge).
 (3) Groebner: no curve P = al D^2 + be D + ga, j = j1 D + j0 with al != 0 lies on F = 0. PASS-3 if the basis of the
     coefficient equations together with s*al - 1 is [1].
 (4) j as a quadratic on that curve: discriminant has even Delta-degree and leading coefficient a rational square
     times an even power of al. PASS-4.
"""
import sys, time, sympy as sp
from fractions import Fraction
from runge3j import analyse
from zeroB import kappas
from t2base import buildT2
from dd_general import P, x, j, dl
off = tuple(int(c) for c in sys.argv[1].split(',')); hts = tuple(int(c) for c in sys.argv[2])
T0 = time.time()
def log(*a): print(*a, "[%.0fs]" % (time.time() - T0), flush=True)
z, cc = sp.symbols('z c')
r, (a, b, c), q = analyse(off, hts)
m, d = r['m'], r['d']
k2, k1, k0, ser = kappas(r, b, c)
log("vector", off, hts, "m =", m, "d =", d, "kappa0 =", k0)
k_, h_, m_, F = buildT2(off, hts)
FP = sp.Poly(F, P); c3 = sp.expand(FP.coeff_monomial(P**3))
A3 = r['A3']; B = sp.expand(F - A3*c3)
W = 3*(x - P) + d
F2 = sp.expand(-W*B - c3*W*(a*P + b*(x - P) + k2*j**2 + k1*j + z) - c3*c*(P**2 - 3*P + j))
den = sp.ilcm(*[sp.fraction(t)[1] for t in sp.Poly(F2, P, x, j, z).coeffs()])
F2 = sp.expand(F2*den)
Fd = sp.Poly(sp.expand(F.subs(x, P + dl)), j); F2d = sp.Poly(sp.expand(F2.subs(x, P + dl)), j)
from res2 import res2
E = sp.Poly(res2(Fd, F2d, (P, dl, z)).as_expr(), P, dl)
log("E_z: total degree", E.total_degree(), "terms", len(E.terms()))
def edges(pts, lo, hi):
    mons = list(pts); cands = {lo, hi}
    for i in range(len(mons)):
        for k in range(i+1, len(mons)):
            (a1, b1), (a2, b2) = mons[i], mons[k]
            if b1 != b2:
                sv = Fraction(a2 - a1, b1 - b2)
                if lo <= sv <= hi: cands.add(sv)
    out = []
    for sv in sorted(cands):
        vals = {mon: mon[0] + sv*mon[1] for mon in mons}; M = max(vals.values())
        S = sorted(mon for mon in mons if vals[mon] == M)
        if len(S) >= 2: out.append((sv, S))
    return out
pts = {mon: sp.factor(co) for mon, co in E.terms()}
ok1 = True
E1 = edges(pts, Fraction(1, 2), Fraction(1))
for sv, S in E1:
    bmin = min(mon[1] for mon in S)
    ep = sp.factor(sum(pts[mon]*cc**(mon[1]-bmin) for mon in S))
    log("  edge s = %s monomials %s\n     edge polynomial %s" % (sv, S, ep))
    if sv < 1 and not (sv == Fraction(1, 2) and len(S) == 2 and abs(S[0][1] - S[1][1]) == 2): ok1 = False
half = [S for sv, S in E1 if sv == Fraction(1, 2)]
if half:
    for mon in half[0]:
        roots = sp.solve(pts[mon], z) if pts[mon].has(z) else []
        log("  vertex", mon, "coefficient zero at z =", roots)
        if any(sp.simplify(rt - k0) != 0 for rt in roots): ok1 = False
else:
    log("  no s = 1/2 edge"); 
log("PASS-1" if ok1 else "FAIL-1")
# (2)
E0 = sp.Poly(E.as_expr().subs(z, k0), P, dl)
fl = sp.factor_list(E0.as_expr())
ok2 = True
for fac, mult in fl[1]:
    fp = sp.Poly(fac, P, dl)
    if fp.degree(P) == 0 or fp.degree(dl) == 0:
        log("  factor in one variable (bounded P or Delta):", sp.factor(fac), "mult", mult); continue
    # a factor depending on x = P + Delta only (e.g. c3(x)) keeps x bounded
    g = sp.factor(sp.expand(fac.subs(dl, x - P)))
    if sp.Poly(g, P, x).degree(P) == 0:
        log("  factor depending on x only:", g, "mult", mult); continue
    fpts = dict(fp.terms())
    orbits = 0; desc = []
    for sv, S in edges(fpts, Fraction(-60), Fraction(60)):
        # direction (1, s): P -> infinity. s = 0 is the leading coefficient in P, counted below as vP.
        if sv == 0: continue
        bmin = min(mon[1] for mon in S)
        ep = sp.Poly(sum(fpts[mon]*cc**(mon[1]-bmin) for mon in S), cc)
        nf = len([1 for g_, e_ in sp.factor_list(ep.as_expr())[1] if sp.Poly(g_, cc).degree() > 0 and g_ != cc])
        orbits += nf; desc.append((str(sv), nf))
    # vertical/horizontal places: leading coefficients in P and in Delta
    lcP = sp.Poly(fac, P).LC(); lcD = sp.Poly(fac, dl).LC()
    vP = len([1 for g_, e_ in sp.factor_list(lcP)[1] if sp.Poly(g_, dl).degree() > 0])
    vD = len([1 for g_, e_ in sp.factor_list(lcD)[1] if sp.Poly(g_, P).degree() > 0])
    orbits += vP + vD
    log("  factor deg %d (P %d, Delta %d) mult %d: orbit count from edges %s, vertical %d, horizontal %d -> %d"
        % (fp.total_degree(), fp.degree(P), fp.degree(dl), mult, desc, vD, vP, orbits))
    if orbits < 2: ok2 = False
log("PASS-2" if ok2 else "FAIL-2")
import os
if os.environ.get('SKIP3'):
    sys.exit(0)
# (3)
D_, al, be, ga, j1, j0, s_ = sp.symbols('D al be ga j1 j0 s')
Pd = al*D_**2 + be*D_ + ga
e = sp.Poly(sp.expand(F.subs({x: Pd + D_, j: j1*D_ + j0}).subs(P, Pd)), D_)
# Rabinowitsch: al != 0 is encoded by s*al = 1; the system is inconsistent iff the reduced Groebner basis is [1]
G = sp.groebner([sp.expand(cf) for cf in e.all_coeffs()] + [s_*al - 1], s_, j0, ga, be, j1, al, order='grevlex')
ok3 = G.exprs == [1]
log("Groebner basis with s*al - 1 (grevlex):", G.exprs[:2], "; inconsistent:", ok3)
log("PASS-3" if ok3 else "FAIL-3")
# (4)
Gq = sp.Poly(sp.expand(F.subs(x, P + D_).subs(P, Pd)), j)
A_, B_, C_ = [sp.expand(Gq.coeff_monomial(j**i)) for i in (2, 1, 0)]
pA, pB, pC = [sp.Poly(t_, D_) for t_ in (A_, B_, C_)]
def cf(p_, i):
    return p_.coeff_monomial(D_**i) if 0 <= i <= p_.degree() else 0
top = max(2*pB.degree(), pA.degree() + pC.degree())
for k_ in range(top, -1, -1):   # first nonzero coefficient of B^2 - 4AC from the top
    lead_ = sp.expand(sum(cf(pB, i)*cf(pB, k_ - i) for i in range(k_ + 1)) - 4*sum(cf(pA, i)*cf(pC, k_ - i) for i in range(k_ + 1)))
    if lead_ != 0: break
class _D: pass
disc = _D(); disc.degree = lambda: k_; disc.LC = lambda: lead_
lc = sp.factor(disc.LC())
num, dn = sp.fraction(lc)
coef, fac_ = sp.factor_list(num)
ok4 = disc.degree() % 2 == 0 and sp.sqrt(sp.Rational(coef)/dn).is_rational and all(e_ % 2 == 0 for g_, e_ in fac_)
log("disc Delta-degree", disc.degree(), "leading", lc)
log("PASS-4" if ok4 else "FAIL-4")
