"""Zero-ratio regime, step (B): fix Delta = D (symbolic), let P -> oo along F = 0 with j ~ m P/(9 D).
Expand j and Z = A3 - a(j)P - b(j)Delta - c(j)Y - kappa2 j^2 - kappa1 j in s = 1/P and report the
coefficients of the non-negative powers of P (they must vanish for P^1, P^2, ...)."""
import sys, sympy as sp
from runge3 import run, K as KL, lam, jof
from runge3j import analyse
from dd_general import P, x, j
Dl = sp.Symbol('D'); s = sp.Symbol('s')
KD = sp.QQ.frac_field(Dl)
def ser_mul(u, v, N):
    w = [KD.zero]*(N+1)
    for i, a in enumerate(u[:N+1]):
        if a == KD.zero: continue
        for k, b in enumerate(v[:N+1-i]): w[i+k] += a*b
    return w
def kappas(r, b, c):
    m = r['m']; jl = jof(m)
    al0 = KL.to_sympy(r['alpha0']); mu0 = KL.to_sympy(r['mus'][0]); y0 = KL.to_sympy(r['y0'])
    Q0 = sp.together(al0 - b.subs(j, jl)*mu0 - c.subs(j, jl)*y0)
    ser = sp.expand(sp.series(Q0, lam, 0, 1).removeO())
    qm2, qm1, q00 = [ser.coeff(lam, e) for e in (-2, -1, 0)]
    A = sp.Rational(m, 9)
    return qm2/A**2, 2*qm2/A + qm1/A, -qm2 + qm1 + q00, ser
def evalser(expr, jser, N, shift):
    """expr polynomial in P, x, j; P = 1/s, x = 1/s + D, j = jser (series in s times 1/s).
    returns series of s^shift * expr to order N."""
    pe = sp.Poly(sp.expand(expr), P, x, j)
    out = [KD.zero]*(N+1)
    # precompute powers
    Pp = {}; 
    for (a, bb, cc), co in pe.terms():
        # s^shift * P^a x^bb j^cc = s^(shift - a - bb - cc) * (1 + D s)^bb * (s j)^cc
        e0 = shift - a - bb - cc
        assert e0 >= 0, (a, bb, cc, shift)
        xs = [KD.one, KD.from_sympy(Dl)] + [KD.zero]*N
        t = [KD.one] + [KD.zero]*N
        for _ in range(bb): t = ser_mul(t, xs, N)
        for _ in range(cc): t = ser_mul(t, jser, N)
        cco = KD.from_sympy(sp.sympify(co))
        for i in range(N+1-e0): out[i+e0] += cco*t[i]
    return out
def run_B(off, hts, N=6):
    r, (a, b, c), q = analyse(off, hts)
    m = r['m']; d = r['d']
    k2, k1, k0, ser = kappas(r, b, c)
    from t2base import buildT2
    F = buildT2(off, hts)[3]
    Fp = sp.Poly(F, P, x, j); NF = Fp.total_degree() if False else max(aa+bb+cc for (aa, bb, cc) in Fp.monoms())
    # solve for s*j = sum js_i s^i
    js = []
    for k in range(N+1):
        sym = sp.Symbol('JS')
        trial0 = js + [KD.zero]; trial1 = js + [KD.one]
        # need series of s^NF F, with s j = trial
        pad = lambda L: L + [KD.zero]*(N+1-len(L))
        NE = N + 2 if k == 0 else order0 + k
        f0 = evalser(F, pad(trial0), NE, NF + 2); f1 = evalser(F, pad(trial1), NE, NF + 2)
        # find first nonzero order
        lowest = next(i for i in range(N+3) if f0[i] != KD.zero or f1[i] != KD.zero) if k == 0 else None
        if k == 0:
            # leading: quadratic in JS possibly; find order where it first depends on JS
            o = next(i for i in range(N+3) if f1[i] != f0[i])
            fs = sp.Poly(sp.expand(sum(KD.to_sympy(cf)*sp.Symbol('t')**0 for cf in [])), sp.Symbol('t')) if False else None
            # solve exactly with sympy at order o
            JSs = sp.Symbol('JS')
            ex = sp.expand(evalser_sym(F, JSs, o, NF + 2))
            sols = [z for z in sp.solve(ex, JSs) if z != 0]
            sel = [z for z in sols if sp.simplify(z - sp.Rational(m, 3)/(3*Dl + d)) == 0]
            assert sel, (sols,)
            js.append(KD.from_sympy(sel[0])); order0 = o
        else:
            a1 = f1[order0 + k] - f0[order0 + k]; a0 = f0[order0 + k]
            js.append(-a0/a1)
    pad = lambda L: L + [KD.zero]*(N+1-len(L))
    jser = pad(js)
    # check F vanishes to the computed order
    fchk = evalser(F, jser, order0 + N, NF + 2)
    assert all(v == KD.zero for v in fchk[:order0 + N + 1]), "F not solved"
    # Z: polynomial part, times s^SH
    Zpoly = sp.expand(r['A3'] - a*P - b*(x - P) - k2*j**2 - k1*j)
    SH = 4
    zp = evalser(Zpoly, jser, N, SH)
    # Y = (P^2 - 3P + j)/(3D + d): c(j) Y
    cY = sp.expand(c*(P**2 - 3*P + j))
    yp = evalser(cY, jser, N, SH)
    inv = KD.one/KD.from_sympy(3*Dl + d)
    tot = [zp[i] - yp[i]*inv for i in range(N+1)]
    return dict(m=m, k0=k0, js=[sp.factor(KD.to_sympy(v)) for v in js[:3]],
                Zser=[sp.factor(KD.to_sympy(v)) for v in tot], SH=SH)
def evalser_sym(F, JS, order, shift):
    """coefficient of s^order in s^shift F(1/s, 1/s + D, JS/s) as a sympy expression."""
    e = sp.expand(F.subs({j: JS/s, x: 1/s + Dl}).subs(P, 1/s) * s**shift)
    return e.coeff(s, order)
if __name__ == "__main__":
    off = tuple(int(c) for c in sys.argv[1].split(',')); hts = tuple(int(c) for c in sys.argv[2])
    R = run_B(off, hts)
    print("m", R['m'], "kappa0", R['k0'])
    print("s j series start:", R['js'])
    for i, v in enumerate(R['Zser']):
        print("coefficient of P^%d:" % (R['SH'] - i), v)
