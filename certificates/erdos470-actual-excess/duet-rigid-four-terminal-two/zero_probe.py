import sys, sympy as sp
from runge3 import run, K, lam, jof
from runge3j import analyse
from dd_general import j
off = tuple(int(c) for c in sys.argv[1].split(',')); hts = tuple(int(c) for c in sys.argv[2])
r, (a, b, c), q = analyse(off, hts)
m = r['m']; jl = jof(m)
al0 = K.to_sympy(r['alpha0']); mu0 = K.to_sympy(r['mus'][0]); y0 = K.to_sympy(r['y0'])
Q0 = sp.together(al0 - b.subs(j, jl)*mu0 - c.subs(j, jl)*y0)
Q0s = sp.series(Q0, lam, 0, 2)
print("Q0(lam) near 0:", Q0s)
al1 = K.to_sympy(r['alpha1']); y1 = K.to_sympy(r['y1'])
print("check identity a+b lam+c y1 = alpha1:", sp.simplify(a.subs(j, jl) + b.subs(j, jl)*lam + c.subs(j, jl)*y1 - al1))
