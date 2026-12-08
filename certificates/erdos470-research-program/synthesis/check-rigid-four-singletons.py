"""Exact elimination identities for four singleton exterior primes; no search over cores."""
from math import gcd
import sympy as sp

P, x, delta, j = sp.symbols('P x delta j')
L = P/3
rows = [
    ((2, 4, 8), 100, 419, -sp.Rational(55000, 62217)),
    ((-2, 2, 4), 100, 299, -sp.Rational(5000, 50697)),
    ((-2, 2, 8), 292, 635, -sp.Rational(42632, 377397)),
    ((-2, 4, 8), 292, 1427, -sp.Rational(298424, 1854729)),
]
for offsets, a, b, exceptional in rows:
    k = 3 - sum(offsets)
    h = 1 - 2*sum(offsets) + sum(c*c for c in offsets)
    m = 3*h - k*k
    assert a == 2*m
    W = 3*(x-P) + 9-k
    H = sp.prod(x+c for c in offsets)
    S = sp.prod(x+c+1 for c in offsets)
    Wt = (L-1)*W + 9*L*(L-1) + j
    F = sp.expand(18*((L-1)*S*(Wt+W) - L*H*Wt - W*(L+(x-P)/6)))
    assert F.coeff(P, 2) == a*x+b
    F1 = F.coeff(j)
    F0 = F.subs(j, 0)
    assert sp.Poly(F1+18*x**2*(x-P), P, x).total_degree() <= 2
    assert sp.Poly(F0-a*x*P**2, P, x).total_degree() <= 2
    z = -sp.Rational(b, a)
    at_z = sp.expand(F.subs(x, z))
    U, V = at_z.coeff(P), at_z.subs(P, 0)
    assert sp.expand(at_z-U*P-V) == 0
    assert sp.solve(U, j) == [exceptional]
    u = U.coeff(j)
    assert u != 0
    G = sp.cancel((F-at_z)/(x-z))
    assert sp.Poly(G, P, x, j, domain=sp.QQ)
    F2 = sp.expand(U*(x-P-z)-V-u*sp.Rational(m, 9)*(x-z))
    # For linear polynomials in j, the determinant vanishes at every common zero.
    determinant = F.coeff(j)*F2.subs(j, 0)-F2.coeff(j)*F.subs(j, 0)
    quotient = sp.cancel(-determinant/(a*x+b))
    # P>=2 and delta>=0. Recenter at 2 to check every coefficient is nonnegative.
    cert = sp.Poly(sp.expand(quotient.subs(x, P+delta).subs(P, P+2)), P, delta, domain=sp.QQ)
    assert all(c > 0 for c in cert.coeffs()) and cert.coeff_monomial(1) > 0
    print(offsets, 'm =', m, 'forbidden j =', exceptional, 'positive residual verified')
