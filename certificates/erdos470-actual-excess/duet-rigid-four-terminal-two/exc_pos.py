"""Reducible g_j (a negative rational root): the positive root is quadratic; show a bounded lattice
function with irrational limit exists. Kernel of a + b lam + c/(3 lam) gives Lin = aP + b Delta + c Y bounded."""
import sys, sympy as sp
from runge3 import run, K, lam
from drive_pos import reducible_js
from dd_general import OFFS
def check(off, hts, r=None):
    r = r or run(off, hts); m = r['m']; out = []
    for jv, root in reducible_js(m):
        g = sp.Poly(81*lam**3 + 9*jv*lam**2 + 9*jv*lam - m, lam)
        hq = sp.Poly(sp.quo(g, sp.Poly(lam - root, lam)), lam)
        assert sp.rem(g, sp.Poly(lam - root, lam)).is_zero and hq.degree() == 2
        assert not any(rt.is_rational for rt in sp.Poly(hq, lam).all_roots())
        pos = [z for z in hq.nroots() if z.is_real and z > 0]
        def red(kel):
            e = sp.together(sp.factor(K.to_sympy(kel))); N, D = sp.fraction(e)
            Dp = sp.Poly(D, lam).rem(hq); assert not Dp.is_zero
            return (sp.Poly(N, lam).rem(hq) * Dp.invert(hq)).rem(hq)
        co = lambda p: [p.as_expr().coeff(lam, 0) if p.degree() <= 0 else p.all_coeffs()[-1], p.all_coeffs()[-2] if p.degree() == 1 else 0]
        y1 = red(r['y1']); y0 = red(r['y0']); mu0 = red(r['mus'][0])
        # kernel: a + b lam + c y1 = 0
        Mk = sp.Matrix([[1, 0], [0, 1], co(y1)]).T   # columns 1, lam, y1 in coords (1, lam)
        ker = Mk.nullspace()[0]
        a, b, c = ker
        lim = (-(sp.Poly(b, lam)*mu0) - sp.Poly(c, lam)*y0).rem(hq)
        irr = co(lim)[1] != 0
        out.append((jv, root, hq.as_expr(), [float(z) for z in pos], (a, b, c), lim.as_expr(), irr))
    return out
if __name__ == "__main__":
    for o in OFFS:
        for hh in [(1,1,1), (2,1,1), (1,2,1), (1,1,2)]:
            for row in check(o, hh):
                print(o, hh, "j=%s root %s quad %s pos roots %s kernel %s Lin limit %s irrational %s" % row)
