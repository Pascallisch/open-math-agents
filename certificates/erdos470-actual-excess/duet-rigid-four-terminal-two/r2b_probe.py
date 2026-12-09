"""Probe: size of the lattice denominator D_j and of Q0's coordinates for one class (no certification)."""
import sys, sympy as sp
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from runge3j import analyse
from runge3 import run
from dd_general import P, x, j
off = tuple(int(c) for c in sys.argv[1].split(',')); hts = tuple(int(c) for c in (sys.argv[2].split(',') if ',' in sys.argv[2] else sys.argv[2]))
r, abc, q = analyse(off, hts)
A3 = sp.Poly(r['A3'], x, P, j)
DA = sp.ilcm(*[sp.fraction(c)[1] for c in A3.coeffs()])
print("m", r['m'], "n", r['n'], "D_A", DA, "A3 x-degree", sp.Poly(r['A3'], x).degree())
for nm, v in zip("abc", abc): print(nm, "num/den degrees in j:", [sp.Poly(t, j).degree() for t in sp.fraction(sp.together(v))])
for jv in [int(a) for a in sys.argv[3].split(',')]:
    vals = [sp.Rational(sp.together(v).subs(j, jv)) for v in abc]
    Dj = sp.ilcm(DA, *[sp.fraction(v)[1] for v in vals])
    qv = [sp.Rational(sp.together(t).subs(j, jv)) for t in q]
    lam = sp.Symbol('lam'); g = sp.Poly(81*lam**3 + 9*jv*lam**2 + 9*jv*lam - r['m'], lam)
    lr = [z for z in g.nroots(n=50) if z.is_real and z > 0][0]
    Q0 = qv[0] + qv[1]*lr + qv[2]*lr**2
    fr = sp.Float(Q0*Dj, 60); dist = abs(fr - sp.Integer(sp.floor(fr + sp.Rational(1,2))))/Dj
    print("j", jv, "lam %.6f" % lr, "log10 D_j %.1f" % sp.log(Dj, 10).evalf(), "Q0 %.6g" % Q0, "eta_j ~ %.3g" % dist,
          "log10 a,b,c dens", ["%.1f" % sp.log(sp.fraction(v)[1], 10).evalf() for v in vals])
