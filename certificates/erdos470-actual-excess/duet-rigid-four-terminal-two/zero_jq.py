"""On P = al D^2 + be D + ga (x = P + D): F as a quadratic A j^2 + B j + C in j. Report Delta-degrees and
leading coefficients of A, B, C and of the discriminant."""
import sys, sympy as sp
from t2base import buildT2
from dd_general import P, x, j
off = tuple(int(c) for c in sys.argv[1].split(',')); hts = tuple(int(c) for c in sys.argv[2])
F = buildT2(off, hts)[3]
D, al, be, ga = sp.symbols('D al be ga')
Pd = al*D**2 + be*D + ga
G = sp.Poly(sp.expand(F.subs(x, P + D).subs(P, Pd)), j)
A, B, C = [sp.Poly(G.coeff_monomial(j**i), D) for i in (2, 1, 0)]
for nm, p in (("A", A), ("B", B), ("C", C)):
    print(nm, "deg", p.degree(), "lead", sp.factor(p.LC()))
disc = sp.Poly(sp.expand(B.as_expr()**2 - 4*A.as_expr()*C.as_expr()), D)
print("disc deg", disc.degree(), "lead", sp.factor(disc.LC()))
print("disc second", sp.factor(disc.all_coeffs()[1]))
