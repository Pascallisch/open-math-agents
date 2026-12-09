import sys, sympy as sp, mpmath as mp
from runge3j import analyse
from zeroB import kappas
from t2base import buildT2
from dd_general import P, x, j
mp.mp.dps = 400
off = tuple(int(c) for c in sys.argv[1].split(',')); hts = tuple(int(c) for c in sys.argv[2])
r, (a, b, c), q = analyse(off, hts); m, d = r['m'], r['d']
k2, k1, k0, ser = kappas(r, b, c)
F = buildT2(off, hts)[3]
Zexpr = r['A3'] - a*P - b*(x - P) - c*(P**2 - 3*P + j)/(3*(x - P) + d) - k2*j**2 - k1*j
Fq = sp.Poly(F, j); fs = [sp.lambdify((P, x), Fq.coeff_monomial(j**i), 'mpmath') for i in (2, 1, 0)]
Zf = sp.lambdify((P, x, j), Zexpr, 'mpmath')
RW = lambda w_: mp.mpf(-3)*(2561941275*w_ + 1705283924)/588999842
print("kappa0", float(k0), "a,b,c degrees in j:", [sp.Poly(t, j).degree() for t in (a, b, c)])
for Pe, De in [(20, 10), (20, 11), (20, 15), (20, 19), (30, 15), (30, 17), (30, 25), (40, 20), (40, 30)]:
    Pv = mp.mpf(10)**Pe; Dv = mp.mpf(10)**De; xv = Pv + Dv
    A2, A1, A0 = [f(Pv, xv) for f in fs]
    disc = A1**2 - 4*A2*A0
    for sg in (1, -1):
        jv = (-A1 + sg*mp.sqrt(disc))/(2*A2)
        print("P=1e%d D=1e%d u=%s: j*D/P=%s  Z=%s  r(w)=%s" % (Pe, De, mp.nstr(Dv**2/Pv, 4), mp.nstr(jv*Dv/Pv, 8), mp.nstr(Zf(Pv, xv, jv), 12), mp.nstr(RW(Pv/Dv**2), 12)))
