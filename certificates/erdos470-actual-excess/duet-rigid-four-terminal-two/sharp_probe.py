"""Probe: per z-coefficient of E, group B >= 1 terms by B into Q_B(w) (tail-free part with signs; tail part by |.|_T),
compare max |Q_B| on [0, 1201] with the crude bound sum |c| 1201^k.  usage: sharp_probe.py offsets caps"""
exec(open('jr_const.py').read())
import numpy as np
wv = sp.Symbol('w')
for zk in (0, 1, 2):
    QB = {}; tailB = {}
    for (a, b, t8, t9, th, zz), co in Et.items():
        if zz != zk: continue
        p_, q_ = a - M[0], b - M[1]; A = p_ + q_; B = -2*p_ - q_
        if B == 0: continue
        if t8 or t9 or th: tailB[B] = tailB.get(B, 0) + abs(co)*T**(t8+t9+th)*Fr(WMAX)**(-A)
        else: QB.setdefault(B, {}); QB[B][-A] = QB[B].get(-A, 0) + co
    for B in sorted(set(QB) | set(tailB))[:4]:
        q = QB.get(B, {})
        crude = maxabs(q)
        pw = sp.Poly(sum(sp.Rational(c_.numerator, c_.denominator)*wv**k for k, c_ in q.items()), wv) if q else None
        xs_ = np.linspace(0, 1201, 20001)
        act = max(abs(float(pw.eval(sp.Float(t_)))) for t_ in xs_[::200]) if pw else 0
        print("z^%d B=%d deg_w %s crude log10 %.2f sampled max log10 %.2f tail log10 %.2f" % (zk, B, max(q) if q else None, math.log10(float(crude)) if crude else -1, math.log10(act) if act else -1, math.log10(float(tailB.get(B, 0))) if tailB.get(B) else -1))
