"""Uniform tail bound for Lemma JR's constants (E470-C1).  For offsets c_i and any heights a_i (all members of every
class with these offsets), with t = 1/x:
  y_i = t/(1 + c_i t) is majorized coefficientwise by t/(1 - |c_i| t), so sum_{k<=a_i} y_i^k by (1-|c_i|t)/(1-(|c_i|+1)t)
  and sigma by G(t) = prod_i (1-|c_i|t)/(1-(|c_i|+1)t), for 0 < t < 1/(max|c_i|+1).
  Hence |rho(x)| = |x^8 (sigma - sigma_7)| <= R(x) = x^8 (G(1/x) - G_7(1/x)), which is decreasing in x (nonnegative
  tail coefficients).  And h = x^9/H with H = prod (x+c_i)^{a_i}, N = sum a_i >= 9:  |h| <= (x/(x-2))^9 for x >= 3
  (min c_i = -2 and (x-2)^N >= (x-2)^9).  Prints the least x0 = 10^k with max(R(x0), (x0/(x0-2))^9) <= T."""
import sys, sympy as sp
from fractions import Fraction as Fr
T = Fr(sys.argv[1]) if len(sys.argv) > 1 else Fr(8000000)
t = sp.Symbol('t')
for offs in [(2, 4, 8), (-2, 2, 4), (-2, 2, 8), (-2, 4, 8)]:
    G = sp.prod([(1 - abs(c)*t)/(1 - (abs(c) + 1)*t) for c in offs])
    G7 = sp.series(G, t, 0, 8).removeO()
    for k in range(2, 12):
        x0 = 10**k
        R = sp.Rational(x0)**8*(G.subs(t, sp.Rational(1, x0)) - G7.subs(t, sp.Rational(1, x0)))
        Th = sp.Rational(x0, x0 - 2)**9
        if max(R, Th) <= sp.Rational(T.numerator, T.denominator):
            print("offsets", offs, ": x0 = 10^%d gives R(x0) = %.6g and (x0/(x0-2))^9 = %.6g, both <= T = %s" % (k, float(R), float(Th), T))
            break
