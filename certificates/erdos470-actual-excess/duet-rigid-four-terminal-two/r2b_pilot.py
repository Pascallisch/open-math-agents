"""R2b pilot (E470-C1; TAIL_TRANSFER section 12; director 23:25Z approval for class (2,4,8) caps 711 only).
usage: r2b_pilot.py offsets caps jlo jhi P_band [jlist]
Model: the cap-7 model 18 x^7 G_7 of model_run.py (sigma cut after sigma_7, 1/H dropped).  Member equation:
Fc = x^2 F_model + E = 0 with E = 18 (L-1) e8 x (T^2+TW+W^2) - 18 h W^2 (L + Delta/6), |e8|, |h| <= TT for x >= 100
(section 2; tail_bound.py).  Everything certified is an exact rational; floats only in printed summaries.
Per j (S0-S7 of section 12, with the director's 23:41Z coverage conditions made explicit):
  S0 rational roots of g_j; the field of the positive root lambda_j (cubic, or quadratic factor -> Lin route).
  S1 lambda_j isolated by exact bisection.
  S3 Rouche on |w - lt| = r0 for all |s| <= s1 (G(s,w) = s^Deg F(1/s, (1+w)/s)), Taylor coefficients at rational lt.
  S4 real exclusion: band w in [DK, LMAX] outside (lt - r0, lt + r0), 0 < s <= s1: |G| > eps(s) (member tails).
  S5 Cauchy on |s| <= s1 for h(s) = Phi(s, w(s)), with M2 = sup |Phi| on the polydisc |s| <= s1, |z| <= 2 r0;
     member terms by mean value (g1 = inf |G_w|) and |E/(x^2 c3)|.  Bnd(P) bounds |Q_member - Q0| for P >= 2/s1.
  Coverage: asserts 2/s1 <= P_band, so Bnd covers every P >= P_band; P_j = least P >= P_band with Bnd(P) < eta_j;
     no solution has P >= P_j; S7 covers the closed range P_band <= P <= P_j (P_j included although excluded).
  S2 eta_j: exact lower bound for dist(Q0, (1/D) Z), Q0 = h'(0) computed in Q(lambda_j) from G and Phi directly.
  S7 every solution with P in that range has integer Delta with |Delta - lambda P - mu0 - mu1/P| <= tau(P);
     candidates from exact 2D lattice enumeration per dyadic block of L = P/3, then exact filters."""
import sys, math, time
from fractions import Fraction as Fr
import sympy as sp
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from dd_general import P, x, j, L, masks
T0 = time.time()
off = tuple(int(c) for c in sys.argv[1].split(',')); caps = tuple(int(c) for c in (sys.argv[2].split(',') if ',' in sys.argv[2] else sys.argv[2]))
JLO, JHI, PBAND = int(sys.argv[3]), int(sys.argv[4]), Fr(int(sys.argv[5]))
JLIST = [int(c) for c in sys.argv[6].split(',')] if len(sys.argv) > 6 else list(range(JLO, JHI + 1))
DK = Fr(1778279, 10**8); LMAX = Fr(1805, 10**4); TT = Fr(8000000); K = 7
s, w, l, z = sp.symbols('s w l z')
u_ = sp.Symbol('u_')
k_, h_, m = masks(off, caps); d = 9 - k_
sig = sp.expand(sp.series(sp.prod(sum((u_/(1 + c*u_))**i for i in range(a + 1)) for c, a in zip(off, caps)), u_, 0, K + 1).removeO())
xs = sum(sig.coeff(u_, i)*x**(K - i) for i in range(K + 1))
D_ = x - P; W_ = 3*D_ + d; T_ = L*W_ + 9*L*(L - 1) + j
F = sp.expand(18*((L - 1)*xs*(T_**2 + T_*W_ + W_**2) - x**K*L*T_**2))
e8, hh = sp.symbols('e8 hh')
Fc_check = sp.expand(18*((L - 1)*(x**2*xs + e8*x)*(T_**2 + T_*W_ + W_**2) - x**(K + 2)*L*T_**2 - hh*W_**2*(L + D_/6)))
Etail = sp.expand(Fc_check - x**2*F)
assert sp.expand(Etail.subs({e8: 0, hh: 0})) == 0
FP = sp.Poly(F, P); c3 = sp.expand(FP.coeff_monomial(P**3)); c3p = sp.Poly(c3, x)
assert not c3.has(j) and c3p.LC() == 2*(m + 81), (c3p.LC(), m)
n1 = c3p.degree()                      # n + 1
A3p, Bp = sp.div(sp.Poly(F, x, domain=sp.QQ[P, j]), sp.Poly(c3, x, domain=sp.QQ[P, j]))
A3 = sp.expand(A3p.as_expr()); B = sp.expand(Bp.as_expr())
assert sp.expand(A3*c3 + B - F) == 0
DA = sp.ilcm(*[sp.fraction(cf)[1] for cf in sp.Poly(A3, x, P, j).coeffs()])
Deg = sp.Poly(F, P, x).total_degree(); eB = sp.Poly(B, P, x).total_degree()
sub = {P: 1/s, x: (1 + w)/s}
def hom(expr, e):  # s^e expr(1/s, (1+w)/s) as polynomial in s, w, j
    r = sp.expand(sp.cancel(sp.expand(expr.subs(sub, simultaneous=True)*s**e)))
    assert sp.fraction(sp.together(r))[1].free_symbols == set(), "not polynomial"
    return sp.Poly(r, s, w, j)
G = hom(F, Deg); Bh = hom(B, eB); c3h = hom(c3, n1)
q_ = n1 + 1 - eB; assert q_ >= 0, q_
# member tail: |s^Deg E/x^2| <= TT * sum |coef| s^i LMAX^k   (w >= 0 so 1/(1+w) <= 1; E linear in e8, hh)
E8 = sp.expand(Etail.coeff(e8)); EH = sp.expand(Etail.coeff(hh))
e8h = hom(E8, Deg + 1)   # E8/x^2 = E8 s^2/(1+w)^2 ; we bound E8/x * 1/x: s^Deg E8 /x^2 = s^(Deg+2) E8(..)/(1+w)^2
ehh = hom(EH, Deg + 2)
def jsub(Pl, jv):  # {(i,k): Fraction}
    out = {}
    for (i, k, e), cf in Pl.terms():
        out[(i, k)] = out.get((i, k), Fr(0)) + Fr(int(sp.numer(cf)), int(sp.denom(cf)))*jv**e
    return {key: v for key, v in out.items() if v != 0}
def lowpow(dct): return min(i for (i, k) in dct)
# eps(s) = TT * (sum over e8h of |c| s^(i+?) ...): s^Deg E8/x^2 = e8h(s,w) * s / (1+w)^2 * ... recomputed exactly below
def eps_poly(jv):
    a8 = jsub(e8h, jv); ah = jsub(ehh, jv)
    # s^Deg E8 e8/x^2 = e8 * a8(s,w) * s/(1+w)^2 ... a8 = s^(Deg+1) E8(1/s,(1+w)/s); E8/x^2 = E8 s^2/(1+w)^2
    # so s^Deg E8/x^2 = a8 * s /(1+w)^2 ; similarly s^Deg EH/x^2 = ah /(1+w)^2
    tot = {}
    for (i, k), cf in a8.items(): tot[(i + 1, k)] = tot.get((i + 1, k), 0) + abs(cf)
    for (i, k), cf in ah.items(): tot[(i, k)] = tot.get((i, k), 0) + abs(cf)
    return tot
def eps(tot, sv): return TT*sum(cf*sv**i*LMAX**k for (i, k), cf in tot.items())
assert all(i >= Deg - n1 + 1 for (i, k) in eps_poly(JLO)), "Bnd must decrease: tail power"
log = lambda *a_: print(*a_, "[%.0fs]" % (time.time() - T0), flush=True)
log("class", off, caps, "m =", m, "d =", d, "n+1 =", n1, "Deg =", Deg, "deg B =", eB, "q =", q_, "D_A =", DA,
    "; model identity x^2 F + E = Fc checked; tail lowest s-power:", lowpow(eps_poly(JLO)))
# ---------- univariate helpers (exact) ----------
def taylor(dct, lt):  # dct {(i,k)}: poly in s, w -> coefficients of poly in s, z with w = lt + z
    by_i = {}
    for (i, k), cf in dct.items(): by_i.setdefault(i, {})[k] = cf
    out = {}
    for i, cs in by_i.items():
        dmax = max(cs); a = [Fr(cs.get(k, 0)) for k in range(dmax + 1)]
        for r in range(dmax + 1):        # synthetic division Taylor shift
            for t in range(dmax - 1, r - 1, -1):
                a[t] += lt*a[t + 1]
        for k, cf in enumerate(a):
            if cf: out[(i, k)] = cf
    return out
def gsign(gc, v): return sum(c*v**e for e, c in enumerate(gc))
def isolate(gc, lo, hi, bits):  # gc increasing on [lo, hi] with sign change
    while hi - lo > Fr(1, 2**bits):
        mid = (lo + hi)/2
        if gsign(gc, mid) > 0: hi = mid
        else: lo = mid
    return lo, hi
def enc(coords, lo, hi):  # sum c_e lam^e on [lo, hi], 0 < lo
    L_ = U_ = Fr(0)
    for e, c in enumerate(coords):
        a, b = c*lo**e, c*hi**e
        L_ += min(a, b); U_ += max(a, b)
    return L_, U_
def minabs_g(gc, a, b, NS=256):   # exact lower bound of |sum gc[e] w^e| on [a, b], 0 <= a; 0 if not separated
    best = None
    for i in range(NS):
        lo_, hi_ = a + (b - a)*i/NS, a + (b - a)*(i + 1)/NS
        L_ = sum(c*(lo_**e if c > 0 else hi_**e) for e, c in enumerate(gc)); U_ = sum(c*(hi_**e if c > 0 else lo_**e) for e, c in enumerate(gc))
        if L_ <= 0 <= U_: return Fr(0)
        v = min(abs(L_), abs(U_)); best = v if best is None else min(best, v)
    return best
def frac_of(c): return Fr(int(sp.numer(c)), int(sp.denom(c)))
# ---------- 2D lattice enumeration: all L in [X0, X1], integer p with |alpha L + beta + p| <= ep ----------
def enum2d(alpha, beta, ep, X0, X1):
    # scaled lattice: v(L, p) = ((L - X0)/(X1 - X0 + 1), (alpha L + beta + p)/ep) must lie in [0,1] x [-1,1]
    Sx = Fr(1, X1 - X0 + 1); Sy = 1/ep
    b1 = [Sx, alpha*Sy]; b2 = [Fr(0), Sy]          # coefficients (L, p) -> b1*L + b2*p
    t = [-X0*Sx, beta*Sy]
    B = [[b1, (1, 0)], [b2, (0, 1)]]
    dot = lambda u, v: u[0]*v[0] + u[1]*v[1]
    # Gauss reduction
    while True:
        if dot(B[0][0], B[0][0]) > dot(B[1][0], B[1][0]): B.reverse()
        mu = dot(B[0][0], B[1][0])/dot(B[0][0], B[0][0]); r = round(mu)
        if r == 0: break
        B[1] = [[B[1][0][0] - r*B[0][0][0], B[1][0][1] - r*B[0][0][1]], (B[1][1][0] - r*B[0][1][0], B[1][1][1] - r*B[0][1][1])]
    (u1, i1), (u2, i2) = B
    det = u1[0]*u2[1] - u1[1]*u2[0]
    corners = [(cx, cy) for cx in (0, 1) for cy in (-1, 1)]
    # v = c1 u1 + c2 u2 + t in box  <=> c = M^-1 (v - t)
    def coords(v): # solve c1 u1 + c2 u2 = v
        return ((v[0]*u2[1] - v[1]*u2[0])/det, (u1[0]*v[1] - u1[1]*v[0])/det)
    cs = [coords((cx - t[0], cy - t[1])) for cx, cy in corners]
    c2lo, c2hi = math.ceil(min(c[1] for c in cs)), math.floor(max(c[1] for c in cs))
    out = []; work = 0
    for c2 in range(c2lo, c2hi + 1):
        # constraints on c1 from 0 <= vx <= 1, -1 <= vy <= 1 with v = c1 u1 + c2 u2 + t
        lo_, hi_ = None, None; ok = True
        for comp, (a_, b_) in ((0, (0, 1)), (1, (-1, 1))):
            base = c2*u2[comp] + t[comp]; coef = u1[comp]
            if coef == 0:
                if not (a_ <= base <= b_): ok = False
                continue
            r1, r2 = (a_ - base)/coef, (b_ - base)/coef
            r1, r2 = min(r1, r2), max(r1, r2)
            lo_ = r1 if lo_ is None else max(lo_, r1); hi_ = r2 if hi_ is None else min(hi_, r2)
        if not ok or lo_ is None: continue
        for c1 in range(math.ceil(lo_), math.floor(hi_) + 1):
            work += 1
            Lv = c1*i1[0] + c2*i2[0]; pv = c1*i1[1] + c2*i2[1]
            if X0 <= Lv <= X1 and abs(alpha*Lv + beta + pv) <= ep: out.append((Lv, pv))
            if work > 10**6: raise RuntimeError("enumeration too large")
    return out, work
# ---------- per j ----------
lam = sp.Symbol('lam')
def run_j(jv):
    rec = {'j': jv}
    gc = [Fr(-m), Fr(9*jv), Fr(9*jv), Fr(81)]
    gpoly = sp.Poly(81*l**3 + 9*jv*l**2 + 9*jv*l - m, l, domain=sp.QQ)
    fac = sp.factor_list(gpoly)[1]
    # positive real root: g increasing for l > 0; g(0) = -m < 0
    hi0 = Fr(1)
    while gsign(gc, hi0) <= 0: hi0 *= 2
    lo, hi = isolate(gc, Fr(0), hi0, 140)
    gm = None
    for f_, e_ in fac:
        fl = [Fr(int(sp.numer(c)), int(sp.denom(c))) for c in f_.all_coeffs()[::-1]]
        if gsign(fl, lo)*gsign(fl, hi) <= 0 or gsign(fl, lo) == 0: gm = f_; break
    assert gm is not None
    deg = gm.degree(); rec['route'] = {3: 'cubic', 2: 'quadratic-Lin', 1: 'RATIONAL-ROOT'}[deg]
    if deg == 1: rec['status'] = 'SEPARATE (rational lambda)'; return rec
    red = lambda p: sp.Poly(p, l, domain=sp.QQ).rem(gm)
    inv = lambda p: sp.Poly(p, l, domain=sp.QQ).invert(gm)
    def coordsF(p):
        cl = red(p).all_coeffs()[::-1]; cl = [frac_of(c) for c in cl] + [Fr(0)]*3; return cl[:deg]
    Gd = jsub(G, jv); c3d = jsub(c3h, jv); Bd = jsub(Bh, jv)
    def at0(dct, di=0, dk=0):   # d^di/ds^di d^dk/dw^dk at s=0, as a polynomial in l (exact, divided by factorials not applied)
        e = 0
        for (i, k), cf in dct.items():
            if i != di or k < dk: continue
            e += sp.Rational(cf.numerator, cf.denominator)*math.factorial(i)*sp.ff(k, dk)*l**(k - dk)
        return sp.Poly(e, l, domain=sp.QQ)
    # Phi pieces as dicts; (3w + d s)
    def pmul(a, b):
        o = {}
        for (i, k), c in a.items():
            for (i2, k2), c2 in b.items():
                o[(i + i2, k + k2)] = o.get((i + i2, k + k2), 0) + c*c2
        return {kk: v for kk, v in o.items() if v != 0}
    def padd(*ps):
        o = {}
        for p_ in ps:
            for kk, v in p_.items(): o[kk] = o.get(kk, 0) + v
        return {kk: v for kk, v in o.items() if v != 0}
    sc = lambda p_, c: {kk: v*c for kk, v in p_.items()}
    Wd = {(0, 1): Fr(3), (1, 0): Fr(d)}; Yn = {(0, 0): Fr(1), (1, 0): Fr(-3), (2, 0): Fr(jv)}
    sq = {(q_, 0): Fr(1)}
    if deg == 3:
        # phi0(l) = -(s^q Bh/c3h)(0, l); solve a + b l + c/(3 l) = phi0 in Q(l)
        phi0 = (-(at0(Bd) if q_ == 0 else sp.Poly(0, l, domain=sp.QQ))*inv(at0(c3d))).rem(gm)
        rhs = coordsF(phi0.as_expr())
        cols = [coordsF(1), coordsF(l), coordsF((inv(3*l)).as_expr())]
        Mx = sp.Matrix(3, 3, lambda r, cc: sp.Rational(cols[cc][r].numerator, cols[cc][r].denominator))
        sol = Mx.LUsolve(sp.Matrix([sp.Rational(v.numerator, v.denominator) for v in rhs]))
        a, b, c = [frac_of(v) for v in sol]
        N = padd(sc(pmul(pmul(sq, Bd), Wd), -1), sc(pmul(pmul({(0, 0): a, (0, 1): b}, c3d), Wd), -1), sc(pmul(Yn, c3d), -c))
        Dn = pmul(c3d, Wd)
        Dlat = sp.ilcm(DA, a.denominator, b.denominator, c.denominator)
    else:
        cols = [coordsF(1), coordsF(l), coordsF((inv(3*l)).as_expr())]
        Mk = sp.Matrix(2, 3, lambda r, cc: sp.Rational(cols[cc][r].numerator, cols[cc][r].denominator))
        ker = Mk.nullspace(); assert len(ker) == 1
        v_ = ker[0]*sp.ilcm(*[sp.fraction(t)[1] for t in ker[0]]); g_ = sp.igcd(*[int(t) for t in v_]); v_ = v_/g_
        a, b, c = [frac_of(t) for t in v_]
        N = padd(pmul({(0, 0): a, (0, 1): b}, Wd), sc(Yn, c)); Dn = Wd; Dlat = 1
    rec['abc'] = (a, b, c); rec['D'] = Dlat
    # exact branch data in Q(l): mu0 = -G_s/G_w, mu1, Q0 = h'(0) = (N_s + N_w mu0)/D at (0, l); check N(0,l) = 0, G(0,l) = 0
    assert at0(Gd).rem(gm).is_zero and at0(N).rem(gm).is_zero
    Gw = at0(Gd, 0, 1); Gs = at0(Gd, 1, 0); Gss = at0(Gd, 2, 0); Gsw = at0(Gd, 1, 1); Gww = at0(Gd, 0, 2)
    assert not Gw.rem(gm).is_zero
    iGw = inv(Gw.as_expr())
    mu0 = (-Gs*iGw).rem(gm)
    mu1 = (-(Gss + 2*Gsw*mu0 + Gww*mu0*mu0)*iGw*sp.Poly(sp.Rational(1, 2), l, domain=sp.QQ)).rem(gm)
    Dn0 = at0(Dn); assert not Dn0.rem(gm).is_zero
    Q0 = ((at0(N, 1, 0) + at0(N, 0, 1)*mu0)*inv(Dn0.as_expr())).rem(gm)
    q0c = coordsF(Q0.as_expr()); m0c = coordsF(mu0.as_expr()); m1c = coordsF(mu1.as_expr())
    if all(v == 0 for v in q0c[1:]): rec['status'] = 'SEPARATE (Q0 rational)'; return rec
    # ---- S3: choose s1, r0 (largest s1 first); Taylor at rational lt ----
    lt = (lo + hi)/2; lerr = (hi - lo)/2
    Gt = taylor(Gd, lt); Nt = taylor(N, lt); Dt = taylor(Dn, lt)
    epsT = eps_poly(jv)
    c01 = abs(Gt.get((0, 1), 0)); c00 = abs(Gt.get((0, 0), 0))
    mu0f = float(sum(v*float(lt)**e for e, v in enumerate(m0c)))
    best = None
    for kk in range(6, 27):
        s1 = Fr(1, 2**kk)
        if 2/s1 > PBAND: break                    # coverage: 2/s1 <= P_band required
        for rf in (2, 4, 8):
            r0 = Fr(math.ceil(rf*(abs(mu0f) + 1)*1000), 1000)*s1
            lhs = sum(abs(cf)*s1**i*r0**k for (i, k), cf in Gt.items() if i >= 1)
            rhs = c01*r0 - c00 - sum(abs(cf)*r0**k for (i, k), cf in Gt.items() if i == 0 and k >= 2)
            if not lhs < rhs: continue
            g1 = c01 - sum(k*abs(cf)*s1**i*r0**(k - 1) for (i, k), cf in Gt.items() if k >= 1 and (i, k) != (0, 1))
            if g1 <= 0: continue
            r2 = 2*r0
            Dmin = abs(Dt.get((0, 0), 0)) - sum(abs(cf)*s1**i*r2**k for (i, k), cf in Dt.items() if (i, k) != (0, 0))
            if Dmin <= 0: continue
            Nmax = sum(abs(cf)*s1**i*r2**k for (i, k), cf in Nt.items())
            M2 = Nmax/Dmin
            # S4: real exclusion on band outside (lt - r0, lt + r0); G0(w) = G(0, w), monotone factor check
            G0 = {k: cf for (i, k), cf in Gd.items() if i == 0}
            rest = sum(abs(cf)*s1**i*LMAX**k for (i, k), cf in Gd.items() if i >= 1)
            # |G0(w)| lower bound off the disc: G0 = kappa (1+w)^n1 g_j(w) checked below; g_j increasing
            # exact lower bound of |g_j| on the band pieces outside (lt - r0, lt + r0); no monotonicity assumed (j <= 0 safe)
            pieces = [(DK, min(LMAX, lt - r0)), (max(DK, lt + r0), LMAX)]
            gl = Fr(10**30)
            for (pa, pb) in pieces:
                if pa >= pb: continue
                if jv > 0:   # g_j' = 243 w^2 + 18 j w + 9 j > 0 on w > 0: g_j increasing; the root is not in [pa, pb]
                    ga, gb = gsign(gc, pa), gsign(gc, pb)
                    mg = min(abs(ga), abs(gb)) if ga*gb > 0 else Fr(0)
                else:
                    mg = minabs_g(gc, pa, pb)
                gl = min(gl, mg)
            kap = abs(G0.get(0, 0))/m       # |G0(0)| = kappa * m
            G0lo = kap*gl                    # |G0(w)| >= kappa (1+w)^n1 |g_j(w)| >= kappa |g_j(w)|
            if not G0lo > rest + eps(epsT, s1): continue
            # c3h lower bound on the real band (A3 = -(B+E)/c3 needs c3 != 0) and for |E/(x^2 c3)|
            c3lo = c3d.get((0, n1), 0)       # LC (from (1+w)^n1 s^0 term) ; c3h(0,w) = LC (1+w)^n1 >= LC
            c3lo = abs(Fr(2*(m + 81))) - sum(abs(cf)*s1**i*LMAX**k for (i, k), cf in c3d.items() if i >= 1)
            if c3lo <= 0: continue
            best = dict(s1=s1, r0=r0, g1=g1, M2=M2, c3lo=c3lo, kk=kk); break
        if best: break
    if not best: rec['status'] = 'FAIL (no s1, r0 passed S3/S4/S5 with 2/s1 <= P_band)'; return rec
    # exact check that G0 = kappa (1+w)^n1 g_j(w) with kappa = |G0(0)|/m (used in S4)
    G0e = sp.expand(sum(sp.Rational(cf.numerator, cf.denominator)*w**k for (i, k), cf in Gd.items() if i == 0))
    kapS = sp.Rational(abs(Gd[(0, 0)]).numerator, abs(Gd[(0, 0)]).denominator)/m
    assert sp.expand(G0e + kapS*(1 + w)**n1*(81*w**3 + 9*jv*w**2 + 9*jv*w - m)) == 0 or \
           sp.expand(G0e - kapS*(1 + w)**n1*(81*w**3 + 9*jv*w**2 + 9*jv*w - m)) == 0, "G0 shape"
    s1, r0, g1, M2, c3lo = best['s1'], best['r0'], best['g1'], best['M2'], best['c3lo']
    if lt + r0 < DK or lt - r0 > LMAX:
        # S3/S4 certified with the whole band in the excluded region: no band solution with P >= 1/s1 for this j
        rec.update(s1=s1, r0=r0, M2=M2, eta=Fr(0), Q0=float('nan'), Pj=PBAND, blocks=0, work=0, cands=0, survivors=[],
                   status='PASS-R2B (outside band, S4)')
        rec['route'] += '/outside-band'; return rec
    rec.update(s1=s1, r0=r0, M2=M2)
    tail_off = Deg - n1
    def Bnd(Pv):
        sv = 1/Pv; ev = eps(epsT, sv)
        return 2*M2*sv/s1**2 + (M2/r0)*(ev/g1)/sv + ev/(sv**tail_off*c3lo)
    # ---- S2: eta_j, refining lambda as needed ----
    bits = 140; lo2, hi2 = lo, hi
    while True:
        qlo, qhi = enc(q0c, lo2, hi2)
        Ql, Qh = qlo*Dlat, qhi*Dlat
        if math.floor(Qh) < Ql or (math.floor(Ql) == math.floor(Qh) and Ql != math.floor(Ql)):   # no integer inside
            n_ = math.floor(Ql); eta = min(Ql - n_, n_ + 1 - Qh)/Dlat
            if eta > 0: break
        bits += 60; lo2, hi2 = isolate(gc, lo2, hi2, bits)
        if bits > 2000: rec['status'] = 'FAIL (eta not separated)'; return rec
    rec['eta'] = eta; rec['Q0'] = float((qlo + qhi)/2)
    # P_j = least P >= P_band with Bnd(P) < eta
    if Bnd(PBAND) < eta: Pj = PBAND
    else:
        a_, b_ = PBAND, PBAND
        while not Bnd(b_) < eta: b_ *= 2
        a_ = b_/2
        while b_ - a_ > 1:
            mid = Fr(math.floor((a_ + b_)/2))
            if Bnd(mid) < eta: b_ = mid
            else: a_ = mid
        Pj = Fr(math.ceil(b_))
    rec['Pj'] = Pj
    # ---- S7: residual P in [P_band, P_j] (closed), P = 3 Lv ----
    Llo = math.ceil(PBAND/3); Lhi = math.floor(Pj/3)
    cands = []; work = 0; nblocks = 0
    if Llo <= Lhi:
        need = int(2*math.log2(float(Pj)) + 80)
        if need > bits: lo2, hi2 = isolate(gc, lo2, hi2, need); bits = need
        lt2 = (lo2 + hi2)/2; le2 = (hi2 - lo2)/2
        m0lo, m0hi = enc(m0c, lo2, hi2); m1lo, m1hi = enc(m1c, lo2, hi2)
        m0t = (m0lo + m0hi)/2; m0e = (m0hi - m0lo)/2; m1abs = max(abs(m1lo), abs(m1hi))
        r0p = r0 + lerr
        def tau(Pv):
            sv = 1/Pv; return 2*r0p*sv**2/s1**3 + eps(epsT, sv)/(g1*sv)
        X0 = Llo
        while X0 <= Lhi:
            X1 = min(2*X0 - 1, Lhi); nblocks += 1
            Pmin = 3*X0
            ep = m1abs/Pmin + tau(Pmin) + 3*le2*X1 + m0e
            got, wk = enum2d(3*lt2, m0t, ep, X0, X1); work += wk
            for (Lv, pv) in got:
                Pv = 3*Lv; Dv = -pv
                # fine test with exact enclosures: |Delta - lam P - mu0 - mu1/P| <= tau(P)
                lo_v = Dv - (3*Lv*hi2 + m0hi + max(m1lo/Pv, m1hi/Pv)); hi_v = Dv - (3*Lv*lo2 + m0lo + min(m1lo/Pv, m1hi/Pv))
                if lo_v > tau(Pv) or hi_v < -tau(Pv): continue
                cands.append((Pv, Dv))
            X0 = X1 + 1
    surv = []
    for (Pv, Dv) in cands:
        Wv = 3*Dv + d
        if Dv < 2 or Wv <= 0: continue
        Lv = Pv/3; Tv = jv + Lv*Wv + 9*Lv*(Lv - 1)
        if Tv % Wv != 0 or Tv/Wv <= 0: continue
        Yv = Tv/Wv - Lv
        if deg == 3:
            A3v = Fr(sp.Rational(A3.subs({P: int(Pv), x: int(Pv + Dv), j: jv})))
            Qv = A3v - a*Pv - b*Dv - c*Yv
        else:
            Qv = a*Pv + b*Dv + c*Yv
        q0m = (qlo + qhi)/2
        if abs(Qv - q0m) > Bnd(Pv) + (qhi - qlo): continue
        surv.append((int(Pv), int(Dv)))
    rec.update(blocks=nblocks, work=work, cands=len(cands), survivors=surv,
               status='PASS-R2B' if not surv else 'SURVIVORS')
    return rec
for jv in JLIST:
    try:
        r = run_j(jv)
    except Exception as ex:
        r = {'j': jv, 'status': 'FAIL (%s: %s)' % (type(ex).__name__, ex)}
    if 'Pj' in r:
        log("j %d | %s | D %s | a,b,c %s | s1 2^-%d r0 %.3g M2 %.3g | eta %.3g Q0 %.6g | log10 P_j %.2f | blocks %d work %d cands %d survivors %s | %s" % (
            jv, r['route'], r['D'], tuple(str(v) for v in r['abc']), round(-math.log2(r['s1'])), float(r['r0']), float(r['M2']),
            float(r['eta']), r['Q0'], math.log10(r['Pj']), r['blocks'], r['work'], r['cands'], r['survivors'], r['status']))
    else:
        log("j %d | %s | %s" % (jv, r.get('route', '?'), r['status']))
