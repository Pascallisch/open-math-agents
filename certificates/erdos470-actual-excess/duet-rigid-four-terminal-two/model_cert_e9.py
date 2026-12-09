"""Certificate that every vector of a cap-7 class has the data of the model 18 x^7 G_7.
Tail of sigma after s_7 as e8 x^-8 and the 1/H term as h x^-9, both free symbols. Every vector of a class with a
cap 7 has N >= 9. A deeper tail term e_k x^-k, or the 1/H term at N > 9, is the e8 (or h) term times x^-(k-8)
(or x^-(N-9)) with the same shape. Res_j is at most quadratic in F's coefficients (deg_j Zfun = 2), so each
contribution of such a term to E is the corresponding e8, e8^2, h, h^2 or h e8 contribution divided by a power of x.
That lowers its weighted degree in every direction used, so checking e8 and h suffices.  Checks, for E = Res_j(F, Zfun) at z = kappa0 and with z free:
(1) every monomial whose coefficient involves e8, e9 or h lies at weighted depth >= 5 along (3, 2) below the model's top;
(2) it lies strictly below the model's upper hull at every slope 1/2 <= s <= 1;
(3) in F, the tail terms lie at depth >= 4 along (3, 2, 1);
(The positive-ratio branch needs no check: s_k enters w^5 G at w^k with k >= 8 and 1/H at w^(N+2) >= w^11, while
runge3's mu_0..mu_3 are read at w^4..w^7; see UNIFORM_HEIGHT.md, Lemma B.)
usage: model_cert.py offsets caps"""
import sys, subprocess, sympy as sp
from fractions import Fraction
sys.argv = ['model_run.py', '7', 'x'] + sys.argv[1:]
exec(open('model_run.py').read().split("if script.endswith")[0])
off = tuple(int(c) for c in sys.argv[1].split(',')); caps = tuple(int(c) for c in sys.argv[2])
from runge3j import analyse
from zeroB import kappas
from dd_general import dl
rr, (aa, bb, cc), qq = analyse(off, caps)
k2, k1, k0, ser = kappas(rr, bb, cc)
A3 = rr['A3']; d = rr['d']; m = rr['m']
N = 10; Mx = 10
e8, e9, h, zs = sp.symbols('e8 e9 h z')
k_, h_, m_, F7 = build_model(off, caps)
u = u_
sig = sp.expand(sp.series(sp.prod(sum((u/(1 + c*u))**i for i in range(a + 1)) for c, a in zip(off, caps)), u, 0, 8).removeO())
xs = sum(sig.coeff(u, i)*x**(Mx - i) for i in range(8)) + e8*x**(Mx - 8) + e9*x**(Mx - 9)
Dd = x - P; W = 3*Dd + d; T = L*W + 9*L*(L - 1) + j
Fc = sp.expand(18*((L - 1)*xs*(T**2 + T*W + W**2) - x**Mx*L*T**2 - h*x**(Mx - N)*W**2*(L + Dd/6)))
ok = True
import os
VERB = bool(os.environ.get('VERB'))
# (3) F depth
Fp = sp.Poly(Fc.subs(x, P + dl), P, dl, j)
top = max(3*a + 2*b + c for (a, b, c), co in Fp.terms())
dep = min(top - (3*a + 2*b + c) for (a, b, c), co in Fp.terms() if co.free_symbols & {e8, e9, h})
for sym in (e8, e9, h):
    print("   F %s: first depth along (3,2,1) =" % sym, min(top - (3*a + 2*b + c) for (a, b, c), co in Fp.terms() if sym in co.free_symbols))
print("F: tail depth along (3,2,1) =", dep, "(need >= 4)"); ok &= dep >= 4
def check_E(Zf, label):
    global ok
    E = sp.Poly(sp.expand(sp.resultant(sp.Poly(Fc.subs(x, P + dl), j), sp.Poly(Zf.subs(x, P + dl), j)).as_expr()), P, dl)
    pts0, pts1 = {}, []
    for (a, b), co in E.terms():
        c0 = co.subs({e8: 0, e9: 0, h: 0})
        if c0 != 0: pts0[(a, b)] = c0
        if sp.expand(co - c0) != 0: pts1.append((a, b))
    top0 = max(3*a + 2*b for a, b in pts0)
    for sym in (e8, e9, h):
        ds = [top0 - (3*a + 2*b) for (a, b), co in E.terms() if sym in co.free_symbols]
        print("   %s: first depth along (3,2) = %s" % (sym, min(ds) if ds else None))
    d1 = min(top0 - (3*a + 2*b) for a, b in pts1)
    # slopes: breakpoints of both hulls in [1/2, 1] plus endpoints
    cands = {Fraction(1, 2), Fraction(1)}
    allp = list(pts0) + pts1
    for i in range(len(allp)):
        for k in range(i + 1, len(allp)):
            (a1, b1), (a2, b2) = allp[i], allp[k]
            if b1 != b2:
                sv = Fraction(a2 - a1, b1 - b2)
                if Fraction(1, 2) <= sv <= 1: cands.add(sv)
    margin = min(max(a + sv*b for a, b in pts0) - max(a + sv*b for a, b in pts1) for sv in cands)
    print("%s: tail depth along (3,2) = %d (need >= 5); hull margin over 1/2 <= s <= 1 = %s (need > 0)" % (label, d1, margin))
    if VERB:
        sl = [sv for sv in sorted(cands) if max(a + sv*b for a, b in pts0) - max(a + sv*b for a, b in pts1) == margin]
        print("   E has %d monomials, %d of them touched by the tail; model top weight along (3,2) = %d" % (len(pts0), len(pts1), top0))
        first = [(a, b) for a, b in pts1 if top0 - (3*a + 2*b) == d1]
        cof = dict(E.terms())
        for a, b in first[:3]:
            tailpart = sp.expand(cof[(a, b)] - cof[(a, b)].subs({e8: 0, e9: 0, h: 0}))
            print("   first tail monomial P^%d Delta^%d (depth %d): tail part of its coefficient involves %s" % (a, b, d1, sorted(tailpart.free_symbols & {e8, e9, h}, key=str)))
        print("   smallest hull margin at slopes %s" % [str(v) for v in sl[:4]])
    ok &= d1 >= 5 and margin > 0
Wz = 3*(x - P) + d
Zk = sp.expand(Wz*(A3 - aa*P - bb*(x - P) - k2*j**2 - k1*j - k0) - cc*(P**2 - 3*P + j))
check_E(Zk, "E at z = kappa0")
check_E(sp.expand(Zk + Wz*(k0 - zs)), "E with z free")
print("CERTIFIED" if ok else "NOT CERTIFIED")
