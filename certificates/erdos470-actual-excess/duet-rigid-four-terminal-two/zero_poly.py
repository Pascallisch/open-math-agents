"""Sub-case 2 test: does F(P, P + Delta, j) = 0 contain a curve P = al D^2 + be D + ga, j = j1 D + j0 (al > 0)?"""
import sys, sympy as sp
from t2base import buildT2
from dd_general import P, x, j
off = tuple(int(c) for c in sys.argv[1].split(',')); hts = tuple(int(c) for c in sys.argv[2])
F = buildT2(off, hts)[3]
D, al, be, ga, j1, j0 = sp.symbols('D al be ga j1 j0')
Pd = al*D**2 + be*D + ga
e = sp.Poly(sp.expand(F.subs({x: Pd + D, j: j1*D + j0}).subs(P, Pd)), D)
eqs = [sp.expand(cf) for cf in e.all_coeffs()]
print("number of coefficient equations", len(eqs))
print("leading:", sp.factor(eqs[0]))
print("next:", sp.factor(eqs[1]))
G = sp.groebner(eqs, j0, ga, be, j1, al, order='lex')
print("Groebner basis length", len(G.exprs))
for g in G.exprs[-3:]:
    print("  last:", sp.factor(g))
