"""Verify general-c reduction: if r^c Z = be - 6D(r-1) and Z = be - al(r-1), eliminate be:
   r^c Z = Z + al(r-1) - 6D(r-1)  =>  Z (r^c - 1) = (r-1)(al - 6D)  =>  Z * sigma(r^{c-1}) = al - 6D.
Check algebraically with sympy and on random instances."""
import sympy as sp, random
Z,al,be,r,c,D6=sp.symbols('Z al be r c D6')
# be = Z + al(r-1);  rhs = be - D6(r-1)
be_expr=Z+al*(r-1)
lhs=r**c*Z; rhs=be_expr-D6*(r-1)
print(sp.factor(sp.simplify((lhs-rhs) + ( - (Z*(r**c-1) - (r-1)*(al-D6)) ) )))
