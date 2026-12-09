"""Exact valuations (t-series over Q(c), c^3 = w0) on the z = kappa0 branch P = t^-3, Delta = t^-2 U, j = t^-1 V:
Jacobian of (F, Zfun) in (U, V), its determinant, and the order of the perturbation 18 H (L-1) x^-k (T^2+TW+W^2)
and of the 1/H term.  usage: newton_ex.py offsets heights 30 12"""
import sys
exec(open('b23j.py').read().split('print("j branch done')[0])
from runge3j import analyse
from zeroB import kappas
rr, (aa, bb, cc), qq = analyse(off, hts)
k2, k1, k0, ser = kappas(rr, bb, cc)
A3 = rr['A3']; d = rr['d']
Pq, Dq, jq = sp.symbols('Pq Dq jq')
Wq = 3*Dq + d
Zf = sp.expand((Wq*(A3.subs({P_: Pq, x_: Pq + Dq, j_: jq}) - aa.subs(j_, jq)*Pq - bb.subs(j_, jq)*Dq - k2*jq**2 - k1*jq - k0)
                - cc.subs(j_, jq)*(Pq**2 - 3*Pq + jq)))
Ff = sp.expand(buildT2(off, hts)[3].subs({P_: Pq, x_: Pq + Dq, j_: jq}).subs(Dq, Dq))
Ff = sp.expand(buildT2(off, hts)[3].subs(x_, P_ + Dq).subs({P_: Pq, j_: jq}))
Lq = Pq/3; Tq = Lq*Wq + 9*Lq*(Lq - 1) + jq; Xq = Pq + Dq
Hq = sp.expand(sp.prod((Xq + c_)**a_ for c_, a_ in zip(off, hts)))
pu = spow_cache(u); pv = spow_cache(v)
def tofr(co): return Fr(int(sp.fraction(co)[0]), int(sp.fraction(co)[1]))
def ev(expr):
    """Laurent series of expr(P = t^-3, Delta = t^-2 U, j = t^-1 V): returns (top weight MW, coeff list), coeff i <-> t^(i - MW)"""
    pts = {mon: tofr(co) for mon, co in sp.Poly(expr, Pq, Dq, jq).terms()}
    MW = max(3*a + 2*b + e for a, b, e in pts)
    out = [Z3]*NT
    for (a, b, e), co in pts.items():
        sh = MW - 3*a - 2*b - e
        pr = smul(pu(b), pv(e))
        for i in range(NT - sh): out[i + sh] = kadd(out[i + sh], ksc(co, pr[i]))
    return MW, out
def val(ser_):
    MW, out = ser_
    i = next((i for i in range(NT) if out[i] != Z3), None)
    return None if i is None else i - MW
def shift(s_, k):          # multiply by t^k: (MW, out) -> (MW - k, out)
    return (s_[0] - k, s_[1])
def mulser(s1, s2):
    return (s1[0] + s2[0], smul(s1[1], s2[1]))
def subser(s1, s2):
    MW = max(s1[0], s2[0])
    a1 = [Z3]*(MW - s1[0]) + s1[1]; a2 = [Z3]*(MW - s2[0]) + s2[1]
    return (MW, [kadd(a1[i], ksc(-1, a2[i])) for i in range(NT)])
FU = shift(ev(sp.diff(Ff, Dq)), -2); FV = shift(ev(sp.diff(Ff, jq)), -1)
ZU = shift(ev(sp.diff(Zf, Dq)), -2); ZV = shift(ev(sp.diff(Zf, jq)), -1)
det = subser(mulser(FU, ZV), mulser(FV, ZU))
print("residual valuations: F", val(ev(Ff)), "Z", val(ev(Zf)), "(series length NT = %d)" % NT)
for nm, s_ in (('FU', FU), ('FV', FV), ('ZU', ZU), ('ZV', ZV), ('det', det)): print(nm, "valuation", val(s_))
vH = val(ev(Hq))
for kk in (7, 8, 9):
    rk = sp.expand(18*(Lq - 1)*sp.expand(Hq*sp.prod([1])) )
print("H valuation", vH)
# perturbation in F-terms: 18 H (L-1) s_k x^-k (T^2+TW+W^2): valuation = vH + val((L-1)(T^2+TW+W^2)) + 3k
vq = val(ev(sp.expand((Lq - 1)*(Tq**2 + Tq*Wq + Wq**2))))
print("val((L-1)(T^2+TW+W^2)) =", vq)
for kk in (7, 8):
    om = vH + vq + 3*kk
    print("s_%d term: F-perturbation valuation %d; shifts dU >= %d, dV >= %d" % (kk, om, om + val(ZV) - val(det), om + val(ZU) - val(det)))
vW = val(ev(sp.expand(18*Wq**2*(Lq + Dq/6))))
print("1/H term in F (18 W^2 (L + Delta/6)): valuation %d; shifts dU >= %d, dV >= %d" % (vW, vW + val(ZV) - val(det), vW + val(ZU) - val(det)))
