"""Explicit constants for Lemma JR on one class (E470-C1, proposed).  usage: jr_const.py offsets caps [T]
Self-contained setting.  Model (model_cert_fast's): Fc(P, x, j; e8, e9, h) = 18((L-1) xs (T^2+TW+W^2) - x^9 L T^2
- h W^2 (L + Delta/6)), xs = x^9 sigma_7 + e8 x + e9.  A member of the class satisfies Fc = (x^9/H) F_member with
e8 = rho(x) = x^8 (sigma - sigma_7), e9 = 0, h = x^9/H; tail_bound.py bounds |rho|, |h| <= T for x >= x0, uniformly
in the heights.  Zk_z = W (A3 - aP - b Delta - kappa2 j^2 - kappa1 j - z) - c (P^2 - 3P + j) = W (Z(j) - z)
identically, so E = Res_j(Fc, Zk_z) = f2^2 W^2 (Z(j1) - z)(Z(j2) - z) with f2 = lc_j Fc.
Every monomial is M u^A v^B (u = Delta^2/P >= 1/1201, v = Delta/P <= delta <= 1, A = p+q <= 0, B = -2p-q >= 0).
Output (exact rationals; |.|_T = sum of |coefficients| T^degree in (e8, e9, h)):
  c   = min |l1| on [0,1201];  C0 = max |l0| on [0,1201]   (L = l1 z + l0, the B = 0 part, tail-free)
  Ce_k = sum over B >= 1 monomials of the z^k coefficient |.|_T 1201^(-A)        (|eps_k| <= Ce_k v)
  cf, Cf for f2 likewise (f2/M_f = Lf(w) + O(Cf v), |Lf| >= cf)
  C2P = bound with |eps_2| <= C2P P^-g on the region, g = 5 (needs P >= 1)
  CZ(Cj) = bound |Z(j_b)| <= CZ P^3 given |j_b| <= Cj P/Delta and Delta >= |d|/2
  delta = min(1, c/(2 Ce1), C0/Ce0, c^2/(64 C0 Ce2), cf/(2 Cf));  K = 2Ce0/c + 2 C0 Ce1/c^2 + 128 Ce2 C0^2/c^3
  P0 = max(1201 d^2/4, (4 C2P CZ/c)^(1/2), (32 C2P C0/c^2)^(1/5), x0)
Implication: for P >= P0, sqrt(P/1201) <= Delta <= delta P and |j_b| <= Cj P/Delta, Z(j_b) = r(w) + theta K v, |theta| <= 1."""
import sys, time, math, sympy as sp
from fractions import Fraction as Fr
Targ = Fr(sys.argv[3]) if len(sys.argv) > 3 else Fr(8000000)
sys.argv = sys.argv[:3]
src = open('model_cert_fast.py').read().split("def check_E")[0]
src = src.replace("xs = sum(sig.coeff(u, i)*x**(Mx - i) for i in range(8)) + e8*x**(Mx - 8)",
                  "xs = sum(sig.coeff(u, i)*x**(Mx - i) for i in range(8)) + e8*x**(Mx - 8) + e9*x**(Mx - 9)")
src = "\n".join(l for l in src.splitlines() if not l.startswith(('print("F: tail', 'dep = ', 'top = ')))
exec(src)
T0 = time.time()
def log(*a_): print(*a_, "[%.0fs]" % (time.time() - T0), flush=True)
T = Targ; z = zs; WMAX = 1201
Wz = 3*(x - P) + d
Zk = sp.expand(Wz*(A3 - aa*P - bb*(x - P) - k2*j**2 - k1*j - z) - cc*(P**2 - 3*P + j))
gens = (P, dl, j, e8, e9, h, z)
Fa = sp.Poly(sp.expand(Fc.subs(x, P + dl)), *gens); Za = sp.Poly(sp.expand(Zk.subs(x, P + dl)), *gens)
assert Fa.degree(j) == 2 and Za.degree(j) == 2
def jc(Pl, k):
    return sp.Poly(sum(co*sp.prod([g**ee for g, ee in zip(gens, mon) if g != j]) for mon, co in Pl.terms() if mon[2] == k) or 0, P, dl, e8, e9, h, z)
a0, a1, a2 = (jc(Fa, k) for k in range(3)); b0, b1, b2 = (jc(Za, k) for k in range(3))
E = (a2*b0 - a0*b2)**2 - (a2*b1 - a1*b2)*(a1*b0 - a0*b1)
log("class", off, caps, "m =", m, "d =", d, "kappa0 =", k0, "; E terms", len(E.terms()), "; T =", T)
assert sp.expand(E.as_expr().coeff(z, 2) - (a2.as_expr()*Wz.subs(x, P + dl))**2) == 0, "e2 != f2^2 W^2"
def analyse_poly(terms, zdeg):
    """terms: dict (a, b, e8e, e9e, he, zk) -> Fraction. Returns M, L (dict zk -> {A: coef}), Ce (list), ok."""
    base = [(k[0], k[1]) for k, co in terms.items() if k[2] == k[3] == k[4] == 0]
    M = max(base, key=lambda ab: ab[0] + Fr(3, 4)*ab[1])
    L = {}; Ce = [Fr(0)]*(zdeg + 1); ok = True
    for (a, b, t8, t9, th, zk), co in terms.items():
        p_, q_ = a - M[0], b - M[1]; A = p_ + q_; B = -2*p_ - q_
        if A > 0 or B < 0 or (A == 0 and B == 0 and (a, b) != M): ok = False; continue
        if B == 0:
            if t8 or t9 or th: ok = False
            L.setdefault(zk, {}); L[zk][-A] = L[zk].get(-A, 0) + co
        else:
            Ce[zk] += abs(co)*T**(t8 + t9 + th)*Fr(WMAX)**(-A)
    return M, L, Ce, ok
def tdict(poly, withz=True):
    out = {}
    for mon, co in poly.terms():
        key = tuple(mon) if withz else tuple(mon) + (0,)
        out[key] = out.get(key, 0) + Fr(int(co.p), int(co.q))
    return out
def minabs(coefs):   # coefs: {k: c} polynomial in w; exact lower bound of |.| on [0, WMAX], or 0
    if not coefs: return Fr(0)
    if set(coefs) == {0}: return abs(Fr(coefs[0]))
    w = sp.Symbol('w'); pw = sp.Poly(sum(sp.Rational(c_.numerator, c_.denominator)*w**k for k, c_ in coefs.items()), w)
    if [t for t in pw.real_roots() if 0 <= t <= WMAX]: return Fr(0)
    dmax = sum(abs(Fr(c_))*k*Fr(WMAX)**(k - 1) for k, c_ in coefs.items() if k > 0)
    n = 1
    while True:     # grid bound: |p(w)| >= |p(w_i)| - dmax * step/2
        step = Fr(WMAX, n)
        lb = min(abs(Fr(str(pw.eval(sp.Rational(i*WMAX, n))))) for i in range(n + 1)) - dmax*step/2
        if lb > 0: return lb
        n *= 4
        if n > 4**9: return Fr(0)
def maxabs(coefs): return sum(abs(Fr(c_))*Fr(WMAX)**k for k, c_ in coefs.items())
Et = tdict(E)
M, L, Ce, ok = analyse_poly(Et, 2)
l2, l1, l0 = L.get(2, {}), L.get(1, {}), L.get(0, {})
ok &= all(v_ == 0 for v_ in l2.values())
c = minabs(l1); C0 = maxabs(l0)
log("vertex M = P^%d Delta^%d ; cone and tail-free L: %s ; l1 = %s ; l0 = %s" % (M[0], M[1], ok, l1, l0))
# f2 = lc_j Fc (polynomial in P, dl and the tail)
Ft = tdict(sp.Poly(a2.as_expr(), P, dl, e8, e9, h), withz=False)
Mf, Lf, Cfl, okf = analyse_poly(Ft, 0)
cf = minabs(Lf.get(0, {})); Cf = Cfl[0]
# eps2: P-decay over the region
delta_parts = []
if Ce[1]: delta_parts.append(c/(2*Ce[1]))
if Ce[0]: delta_parts.append(C0/Ce[0])
if Ce[2]: delta_parts.append(c*c/(64*C0*Ce[2]))
if Cf: delta_parts.append(cf/(2*Cf))
delta = min([Fr(1)] + delta_parts) if c > 0 and cf > 0 else Fr(0)
g = None; C2P = Fr(0)
for (a, b, t8, t9, th, zk), co in Et.items():
    if zk != 2: continue
    p_, q_ = a - M[0], b - M[1]
    e_ = Fr(p_ + q_) if q_ >= 0 else Fr(p_) + Fr(q_, 2)
    g = -e_ if g is None else min(g, -e_)
    fac = delta**q_ if q_ >= 0 else Fr(WMAX)**Fr(-q_, 2) if q_ % 2 == 0 else Fr(math.ceil(math.sqrt(WMAX)*10**6), 10**6)**(-q_)
    C2P += abs(co)*T**(t8 + t9 + th)*fac
# CZ as a polynomial in Cj
Cj = sp.Symbol('Cj')
Zp = sp.Poly(sp.expand((A3 - aa*P - bb*(x - P) - k2*j**2 - k1*j).subs(x, P + dl)), P, dl, j)
cYn = sp.Poly(sp.expand((cc*(P**2 - 3*P + j)).subs(x, P + dl)), P, dl, j)
eZ = Fr(-10**9); CZ = 0
for poly_, shift in ((Zp, 0), (cYn, -1)):
    for (al, be, ga), co in poly_.terms():
        p_, q_ = al + ga, be - ga + shift
        e_ = Fr(p_ + q_) if q_ >= 0 else Fr(p_) + Fr(q_, 2)
        eZ = max(eZ, e_)
        fac = sp.Rational(delta.numerator, delta.denominator)**q_ if q_ >= 0 else sp.Integer(WMAX)**sp.Rational(-q_, 2)
        CZ += abs(co)*Cj**ga*fac
CZ = sp.expand(CZ)
K = 2*Ce[0]/c + 2*C0*Ce[1]/c**2 + 128*Ce[2]*C0**2/c**3 if c > 0 else None
okAll = ok and okf and c > 0 and cf > 0 and delta > 0 and g is not None and g > 3 and eZ <= 3
lg = lambda v_: "%.2f" % math.log10(float(v_)) if v_ else "-inf"
log("c = %s ; C0 (log10) = %s ; Ce0, Ce1, Ce2 (log10) = %s, %s, %s" % (c, lg(C0), lg(Ce[0]), lg(Ce[1]), lg(Ce[2])))
log("f2 vertex P^%d Delta^%d, limit %s, cf = %s, Cf (log10) = %s, ok %s" % (Mf[0], Mf[1], Lf, cf, lg(Cf), okf))
log("delta (log10) = %s ; K (log10) = %s ; escape exponent g = %s ; C2P (log10) = %s ; branch exponent eZ = %s" % (lg(delta), lg(K) if K else None, g, lg(C2P), eZ))
cj0 = sp.Rational(abs(m), 9) + 1
CZv = CZ.subs(Cj, cj0)
P0 = max(Fr(WMAX*d*d, 4), Fr(100))   # x0 = 100 from tail_bound.py (T = 8e6)
P0f = max(float(P0), math.sqrt(4*float(C2P)*float(CZv)/float(c)), (32*float(C2P)*float(C0)/float(c)**2)**0.2)
log("CZ(Cj) has degree %d in Cj; with Cj = |m|/9 + 1 = %s: CZ (log10) = %.2f ; P0 (log10, before x0) = %.2f" % (sp.Poly(CZ, Cj).degree(), cj0, math.log10(float(CZv)), math.log10(P0f)))
log("PASS-CONST" if okAll else "FAIL-CONST")
