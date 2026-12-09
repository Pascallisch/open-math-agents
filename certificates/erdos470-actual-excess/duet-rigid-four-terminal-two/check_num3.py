"""Numerical control: on the real lambda-branch of F(P, x, j) = 0 at fixed j, Q = A3 - aP - b Delta - cY
approaches the exact limit Q0 (coordinates from runge3j) as P grows."""
import sys, sympy as sp, mpmath as mp
from runge3j import analyse
from runge3 import lam
from t2base import buildT2
from dd_general import P, x, j
mp.mp.dps = 80
off = tuple(int(c) for c in sys.argv[1].split(',')); hts = tuple(int(c) for c in sys.argv[2]); JV = int(sys.argv[3])
r, (a, b, c), q = analyse(off, hts)
m, d = r['m'], r['d']
F = sp.expand(buildT2(off, hts)[3].subs(j, JV))
lr = [z for z in sp.Poly(81*lam**3 + 9*JV*lam**2 + 9*JV*lam - m, lam).nroots(n=60) if z.is_real and z > 0][0]
Q0 = sum(sp.N(q[e].subs(j, JV), 60)*lr**e for e in range(3))
A3 = sp.lambdify((P, x), r['A3'].subs(j, JV), 'mpmath'); Ff = sp.lambdify((P, x), F, 'mpmath')
dF = sp.lambdify((P, x), sp.diff(F, x), 'mpmath')
av, bv, cv = [mp.mpf(sp.Rational(v.subs(j, JV)).p)/sp.Rational(v.subs(j, JV)).q for v in (a, b, c)]
print(off, hts, "j=%d lambda=%s limit Q0=%s" % (JV, sp.N(lr, 15), sp.N(Q0, 20)))
for e in (4, 6, 8, 12):
    Pv = mp.mpf(10)**e; xv = (1 + mp.mpf(str(lr)))*Pv
    for _ in range(80): xv = xv - Ff(Pv, xv)/dF(Pv, xv)
    Dv = xv - Pv; Yv = (Pv**2 - 3*Pv + JV)/(3*Dv + d)
    print("  P=1e%d  Q=%s" % (e, mp.nstr(A3(Pv, xv) - av*Pv - bv*Dv - cv*Yv, 20)))
