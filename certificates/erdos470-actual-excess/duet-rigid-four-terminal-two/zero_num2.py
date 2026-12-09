import sys, sympy as sp, mpmath as mp
from runge3 import run, K, lam, jof
from runge3j import analyse
from t2base import buildT2
from dd_general import P, x, j
mp.mp.dps = 120
off = tuple(int(c) for c in sys.argv[1].split(',')); hts = tuple(int(c) for c in sys.argv[2])
r, (a, b, c), q = analyse(off, hts)
m = r['m']; d = r['d']; jl = jof(m)
al0 = K.to_sympy(r['alpha0']); mu0 = K.to_sympy(r['mus'][0]); y0 = K.to_sympy(r['y0'])
Q0 = sp.together(al0 - b.subs(j, jl)*mu0 - c.subs(j, jl)*y0)
ser = sp.series(Q0, lam, 0, 1).removeO()
qm2, qm1, q00 = [sp.expand(ser).coeff(lam, e) for e in (-2, -1, 0)]
A = sp.Rational(m, 9)
k2 = qm2/A**2; k1 = 2*qm2/A + qm1/A; k0 = -qm2 + qm1 + q00
print("kappa2, kappa1, kappa0 =", k2, k1, k0, float(k0), flush=True)
k, h, mm, F = buildT2(off, hts)
Zexpr = r['A3'] - a*P - b*(x - P) - c*(P**2 - 3*P + j)/(3*(x - P) + d) - k2*j**2 - k1*j
Zf = sp.lambdify((P, x, j), Zexpr, 'mpmath'); Ff = sp.lambdify((P, x, j), F, 'mpmath')
dF = sp.lambdify((P, x, j), sp.diff(F, x), 'mpmath')
for jv, Pexp in [(10**3, 8), (10**4, 10), (10**5, 12), (10**6, 14), (10**4, 16), (10**6, 20), (10**8, 24)]:
    Pv = mp.mpf(10)**Pexp; xv = Pv*(1 + mp.mpf(m)/(9*jv))
    for _ in range(60):
        xv = xv - Ff(Pv, xv, jv)/dF(Pv, xv, jv)
    print("j=%g P=1e%d theta=%s Delta=%s F=%s Z=%s" % (jv, Pexp, mp.nstr((xv-Pv)/Pv, 6), mp.nstr(xv-Pv, 6), mp.nstr(Ff(Pv,xv,jv),3), mp.nstr(Zf(Pv, xv, jv), 15)), flush=True)
