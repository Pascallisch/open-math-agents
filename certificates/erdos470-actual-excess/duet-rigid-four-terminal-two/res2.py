"""Res_j of two polynomials of degree <= 2 in j by closed formulas, in a polynomial ring (much faster than
sympy's resultant on expressions). Returns the same value as sympy.resultant(f, g) (Sylvester determinant)."""
import sympy as sp
def res2(fj, gj, gens):
    """fj, gj: sympy Polys in the single generator j; gens: generators for the coefficient ring."""
    df, dg = fj.degree(), gj.degree()
    a = [sp.Poly(fj.coeff_monomial(fj.gen**k), *gens) for k in range(df + 1)]
    b = [sp.Poly(gj.coeff_monomial(gj.gen**k), *gens) for k in range(dg + 1)]
    if df == 2 and dg == 2:
        a0, a1, a2 = a; b0, b1, b2 = b
        return (a2*b0 - a0*b2)**2 - (a2*b1 - a1*b2)*(a1*b0 - a0*b1)
    if df == 2 and dg == 1:
        a0, a1, a2 = a; b0, b1 = b
        return a2*b0**2 - a1*b0*b1 + a0*b1**2
    raise ValueError((df, dg))
