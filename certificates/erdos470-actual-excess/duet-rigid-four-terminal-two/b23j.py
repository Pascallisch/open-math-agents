import sys, time, pickle, sympy as sp
from fractions import Fraction as Fr
exec(open('b23fast.py').read().split("# Delta branch:")[0])
w0, u = pickle.load(open('b23_u_%s_%s.pkl' % (sys.argv[1], sys.argv[2]), 'rb'))
from t2base import buildT2
from dd_general import P as P_, x as x_, j as j_, dl as dl_
Fh = sp.Poly(sp.expand(buildT2(off, hts)[3].subs(x_, P_ + dl_)), P_, dl_, j_)
fpts = {mon: Fr(int(sp.fraction(co)[0]), int(sp.fraction(co)[1])) for mon, co in Fh.terms()}
MF = max(3*a + 2*b + e for a, b, e in fpts)
top = {mon: co for mon, co in fpts.items() if 3*mon[0] + 2*mon[1] + mon[2] == MF}
print("F weight", MF, "top monomials", sorted(top), flush=True)
c1 = (Fr(0), Fr(1), Fr(0))
k1 = [mm for mm in top if mm[1:] == (1, 1)][0]; k0_ = [mm for mm in top if mm[1:] == (0, 0)][0]
assert set(top) == {k1, k0_} and k0_[0] == k1[0] + 1, top
co1 = top[k1]; co0 = top[k0_]
v = [ksc(-co0/co1, kinv(c1))] + [Z3]*(NT-1)
pu = spow_cache(u)
for i in range(1, NT):
    pv = spow_cache(v)
    tot = Z3
    for (a, b, e), co in fpts.items():
        sh = MF - 3*a - 2*b - e
        if sh <= i:
            prod_ = smul(pu(b), pv(e))
            tot = kadd(tot, ksc(co, prod_[i - sh]))
    der = ksc(co1, c1)
    v[i] = ksc(-1, kmul(tot, kinv(der)))
print("j branch done [%.0fs]" % (time.time() - T0), flush=True)
# check: F residual at order up to NT-1 should vanish (by construction); also E11 residual
Wmax = int(sys.argv[4]); TAIL = NT - Wmax - 1
pv = spow_cache(v)
mons = [(a, b, e) for a in range(Wmax//3 + 1) for b in range(Wmax//2 + 1) for e in range(Wmax + 1) if 3*a + 2*b + e <= Wmax]
rows = []   # conditions: for k = 1..Wmax, coefficient of t^-k, 3 coords
tails = []
cols = []
for (a, b, e) in mons:
    wt = 3*a + 2*b + e
    s_ = smul(pu(b), pv(e))   # coefficient index i means t^(i - wt)
    cols.append([s_[i] if i < NT else None for i in range(NT)])
import sympy as sp
Mrows = []
for kneg in range(1, Wmax + 1):
    for r in range(3):
        Mrows.append([ (cols[ci][wt - kneg][r] if (wt := 3*m[0] + 2*m[1] + m[2]) - kneg >= 0 else 0) for ci, m in enumerate(mons)])
M = sp.Matrix(Mrows)
ns = M.nullspace()
print("monomials", len(mons), "conditions", len(Mrows), "nullspace dim", len(ns), "[%.0fs]" % (time.time() - T0), flush=True)
# tails: coefficient of t^k for k = 0..TAIL
best = None
for vec in ns:
    tl = []
    for k in range(0, TAIL + 1):
        acc = [Fr(0)]*3
        for ci, m in enumerate(mons):
            wt = 3*m[0] + 2*m[1] + m[2]
            if vec[ci] != 0:
                cf = cols[ci][wt + k]
                q = Fr(int(sp.fraction(vec[ci])[0]), int(sp.fraction(vec[ci])[1]))
                for r in range(3): acc[r] += q*cf[r]
        tl.append(tuple(acc))
    nz = [k for k in range(1, TAIL + 1) if tl[k] != (0, 0, 0)]
    if nz:
        best = (vec, tl, nz); break
if best:
    vec, tl, nz = best
    R = sum(vec[ci]*sp.Symbol('P')**m[0]*sp.Symbol('Delta')**m[1]*sp.Symbol('j')**m[2] for ci, m in enumerate(mons))
    print("FOUND bounded R with nonconstant tail; limit (t^0) =", tl[0], "first nonzero tail order", nz[0])
    print("R =", sp.factor(R) if len(str(R)) < 600 else str(R)[:600])
else:
    print("no nullspace vector with nonzero tail up to order", TAIL)
# numerical control on the real branch: residuals of F and of the eliminant factor, and R - limit vs rho1 t
import mpmath as mpm
mpm.mp.dps = 60
creal = mpm.cbrt(mpm.mpf(w0.numerator)/w0.denominator)
def kev(e): return e[0] + e[1]*creal + e[2]*creal**2
for tt in (mpm.mpf('1e-3'), mpm.mpf('1e-4')):
    Pn = tt**-3; Dn = tt**-2*sum(kev(u[i])*tt**i for i in range(NT)); jn = tt**-1*sum(kev(v[i])*tt**i for i in range(NT))
    Fv = sum(mpm.mpf(co.numerator)/co.denominator*Pn**a*Dn**b*jn**e for (a, b, e), co in fpts.items())
    Fs = sum(abs(mpm.mpf(co.numerator)/co.denominator*Pn**a*Dn**b*jn**e) for (a, b, e), co in fpts.items())
    Ev = sum(mpm.mpf(co.numerator)/co.denominator*Pn**a*Dn**b for (a, b), co in gpts.items())
    Es = sum(abs(mpm.mpf(co.numerator)/co.denominator*Pn**a*Dn**b) for (a, b), co in gpts.items())
    if best:
        Rn = sum(mpm.mpf(int(sp.fraction(vec[ci])[0]))/int(sp.fraction(vec[ci])[1])*Pn**m[0]*Dn**m[1]*jn**m[2] for ci, m in enumerate(mons))
        print("t = %s: |F|/scale = %s, |E|/scale = %s, (R - limit)/t = %s, rho1 = %s" % (mpm.nstr(tt, 3), mpm.nstr(abs(Fv)/Fs, 3),
              mpm.nstr(abs(Ev)/Es, 3), mpm.nstr((Rn - kev(tl[0]))/tt, 12), mpm.nstr(kev(tl[1]), 12)))
