"""jr_sharp.py restricted to the sub-region w = P/Delta^2 <= WB (Delta >= sqrt(P/WB)); WB a positive rational, e.g. 1/100.
(E470-C1, proposed; exploration for narrowing the band.)  usage: jr_sharpw.py offsets caps T WB
Original docstring follows.

Same setting and proof as jr_const.py, with one change: the error of each coefficient is bounded B by B,
    |eps_k| <= sum_{B >= 1} v^B beta_{k,B} <= v * Ce_k(delta),   Ce_k(delta) = sum_B delta^(B-1) beta_{k,B}   (v <= delta),
beta_{k,B} = sum over monomials with that B of |coef| T^(tail degree) 1201^(-A).  jr_const.py used v^B <= v, i.e. delta^(B-1) -> 1.
delta is then the largest value on a log grid (ratio 10^(1/8)) with delta <= min(1, c/(2 Ce1(delta)), C0/Ce0(delta),
c^2/(64 C0 Ce2(delta)), cf/(2 Cf(delta))): every condition of the jr_const proof holds at that delta, since each Ce
increases with delta.  The h1_root conditions (delta_h) are sharpened the same way.  K, C2P, CZ, P0 recomputed at delta."""
import sys
from math import isqrt
from fractions import Fraction as Fr
WB = Fr(sys.argv[4]); sys.argv = sys.argv[:4]
SQ1201_UP = Fr(isqrt(WB.numerator*10**12//WB.denominator) + 1, 10**6)   # > sqrt(WB)
if WB.denominator == 1: WB = int(WB)
src = open('jr_const.py').read().split("Et = tdict(E)")[0]
src = src.replace('WMAX = 1201', 'WMAX = WB')
exec(src)
def betas(terms, zdeg):
    """-> M, L, beta (list over zk of dict B -> beta), ok"""
    base = [(k[0], k[1]) for k, co in terms.items() if k[2] == k[3] == k[4] == 0]
    M_ = max(base, key=lambda ab: ab[0] + Fr(3, 4)*ab[1])
    L_ = {}; bt = [dict() for _ in range(zdeg + 1)]; ok_ = True
    for (a, b, t8, t9, th, zk), co in terms.items():
        p_, q_ = a - M_[0], b - M_[1]; A = p_ + q_; B = -2*p_ - q_
        if A > 0 or B < 0 or (A == 0 and B == 0 and (a, b) != M_): ok_ = False; continue
        if B == 0:
            if t8 or t9 or th: ok_ = False
            L_.setdefault(zk, {}); L_[zk][-A] = L_[zk].get(-A, 0) + co
        else:
            bt[zk][B] = bt[zk].get(B, 0) + abs(co)*T**(t8 + t9 + th)*Fr(WMAX)**(-A)
    return M_, L_, bt, ok_
def Ce_at(bt, dlt): return sum(be*dlt**(B - 1) for B, be in bt.items())
Et = tdict(E)
M, L, bt, ok = betas(Et, 2)
l2, l1, l0 = L.get(2, {}), L.get(1, {}), L.get(0, {})
ok &= all(v_ == 0 for v_ in l2.values())
c = minabs(l1); C0 = maxabs(l0)
Ft = tdict(sp.Poly(a2.as_expr(), P, dl, e8, e9, h), withz=False)
Mf, Lf, btf, okf = betas(Ft, 0); cf = minabs(Lf.get(0, {}))
hres = []
for ak in (a0, a1, a2):
    hres.append(betas(tdict(sp.Poly(ak.as_expr(), P, dl, e8, e9, h), withz=False), 0))
(M0, L0h, bt0, ok0), (M1, L1h, bt1, ok1), (M2, L2h, bt2, ok2) = hres
c1 = minabs(L1h.get(0, {})); c2 = minabs(L2h.get(0, {})); C0h = maxabs(L0h.get(0, {})); C0p = C0h if C0h > 0 else Fr(1)
shape = (M0[0] - M1[0], M0[1] - M1[1]) == (1, -1)
def conds(dlt):
    r = [Fr(1)]
    for num, b_ in ((c/2, bt[1]), (C0, bt[0]), (c*c/(64*C0) if C0 else None, bt[2]), (cf/2, btf[0]),
                    (c1/2, bt1[0]), (c2/2, bt2[0]), (C0p, bt0[0])):
        if num is None: continue
        ce = Ce_at(b_, dlt)
        if ce: r.append(num/ce)
    return min(r)
delta = Fr(0)
if ok and okf and ok0 and ok1 and ok2 and shape and c > 0 and cf > 0 and c1 > 0 and c2 > 0 and k2 != 0:
    for i in range(0, 8*130):
        lg_ = -i/8.0
        dt = Fr(round(10**(lg_ - math.floor(lg_))*10**6), 10**6)*Fr(10)**math.floor(lg_)
        if dt <= conds(dt): delta = dt; break
Ce = [Ce_at(bt[k], delta) for k in range(3)] if delta else [None]*3
lg = lambda v_: "%.2f" % math.log10(float(v_)) if v_ else "-inf"
K = 2*Ce[0]/c + 2*C0*Ce[1]/c**2 + 128*Ce[2]*C0**2/c**3 if delta else None
# C2P, CZ at the new delta (same formulas as jr_const)
g = None; C2P = Fr(0)
for (a, b, t8, t9, th, zk), co in Et.items():
    if zk != 2: continue
    p_, q_ = a - M[0], b - M[1]
    e_ = Fr(p_ + q_) if q_ >= 0 else Fr(p_) + Fr(q_, 2)
    g = -e_ if g is None else min(g, -e_)
    fac = delta**q_ if q_ >= 0 else Fr(WMAX)**((-q_)//2) if q_ % 2 == 0 else Fr(WMAX)**((-q_ - 1)//2)*SQ1201_UP
    C2P += abs(co)*T**(t8 + t9 + th)*fac
Cjs = sp.Symbol('Cj')
Zp = sp.Poly(sp.expand((A3 - aa*P - bb*(x - P) - k2*j**2 - k1*j).subs(x, P + dl)), P, dl, j)
cYn = sp.Poly(sp.expand((cc*(P**2 - 3*P + j)).subs(x, P + dl)), P, dl, j)
eZ = Fr(-10**9); CZterms = []
for poly_, shift in ((Zp, 0), (cYn, -1)):
    for (al, be, ga), co in poly_.terms():
        p_, q_ = al + ga, be - ga + shift
        e_ = Fr(p_ + q_) if q_ >= 0 else Fr(p_) + Fr(q_, 2)
        eZ = max(eZ, e_)
        fac = delta**q_ if q_ >= 0 else Fr(WMAX)**((-q_)//2) if q_ % 2 == 0 else Fr(WMAX)**((-q_ - 1)//2)*SQ1201_UP
        CZterms.append((Fr(int(sp.Rational(abs(co)).p), int(sp.Rational(abs(co)).q))*fac, ga))
Cjh = 8*C0p/c1
CZv = sum(cf_*Cjh**ga for cf_, ga in CZterms)   # exact rational upper bound for |Z| / P^3
okAll = bool(delta) and g is not None and g > 3 and eZ <= 3
P0f = max(   # crude jr_const-style P0, reported for comparison only (float)
    float(Fr(WMAX*d*d, 4)) + 1, 100.0, 4806.0, float(Cjh) + 4 + abs(d),
          math.sqrt(4*float(C2P)*float(CZv)/float(c)) if okAll else 0, (32*float(C2P)*float(C0)/float(c)**2)**0.2 if okAll else 0)
log("sharp: delta (log10) = %s ; Ce0, Ce1, Ce2 (log10) = %s, %s, %s ; K (log10) = %s ; Cj = %.2f ; C2P (log10) = %s ; CZ (log10) = %.2f ; P0 (log10) = %.2f ; g = %s ; eZ = %s" % (
    lg(delta), lg(Ce[0]), lg(Ce[1]), lg(Ce[2]), lg(K), float(Cjh), lg(C2P), math.log10(float(CZv)) if okAll else -1, math.log10(P0f), g, eZ))
# P0 by fixed point: C2P(P0) = sum |coef| T^tdeg fac P0^(g - decay); each term decreases in P0, so a candidate P0 with
# P0 >= base, P0^2 >= 4 C2P(P0) CZ/c and P0^5 >= 32 C2P(P0) C0/c^2 satisfies the conditions for every P >= P0.
from collections import defaultdict
grp = defaultdict(Fr)
for (a, b, t8, t9, th, zk), co in Et.items():
    if zk != 2: continue
    p_, q_ = a - M[0], b - M[1]
    e_ = Fr(p_ + q_) if q_ >= 0 else Fr(p_) + Fr(q_, 2)
    fac = delta**q_ if q_ >= 0 else Fr(WMAX)**((-q_)//2) if q_ % 2 == 0 else Fr(WMAX)**((-q_ - 1)//2)*SQ1201_UP
    grp[-e_ - g] += abs(co)*T**(t8 + t9 + th)*fac          # extra decay beyond P^-g (>= 0)
CZup = CZv   # exact rational (no float)
base = max(Fr(WMAX*d*d, 4) + 1, Fr(4806), Fr(math.ceil(Cjh)) + 4 + abs(d))   # exact ceiling of the rational Cj
P0s = None
if okAll:
    for i in range(0, 8*40):
        cand = Fr(math.ceil(10**(i/8.0)))
        if cand < base: continue
        # cand^-ex exactly for integer ex; for half-integer ex = k/2, divide by the exact lower bound isqrt(10^12 cand^k)/10^6
        C2Pc = sum(v_/cand**ex.numerator if ex.denominator == 1 else v_/Fr(isqrt(10**12*int(cand)**ex.numerator), 10**6) for ex, v_ in grp.items())
        if cand*cand*c >= 4*C2Pc*CZup and cand**5*c*c >= 32*C2Pc*C0: P0s = cand; break
log("sharp P0 (fixed point, log10) = %s" % (lg(P0s) if P0s else None))
print("delta* exact = %s" % delta)
print("sharp P0 exact = %s" % P0s)
log("PASS-SHARP" if okAll and P0s else "FAIL-SHARP")
