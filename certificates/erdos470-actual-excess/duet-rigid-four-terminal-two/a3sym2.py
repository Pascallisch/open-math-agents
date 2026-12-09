"""A3 = polynomial part (in x) of F/c3 = G/g3.  sigma = S/H: true coefficients s_1..s_K0 of the vector,
symbolic e_k for K0 < k <= KS; the 1/H term as h x^-Nh.  Prints which e_k (and h) enter A3."""
import sys, sympy as sp
from dd_general import masks
P, x, j, u, h = sp.symbols('P x j u h')
off = tuple(int(c) for c in sys.argv[1].split(',')); hts = tuple(int(c) for c in sys.argv[2].split('.'))
K0 = int(sys.argv[3]); KS = int(sys.argv[4]); Nh = int(sys.argv[5])
k, hh, m = masks(off, hts); d = 9 - k
sigu = sp.series(sp.prod(sum((u/(1+c*u))**i for i in range(a+1)) for c, a in zip(off, hts)), u, 0, KS+1).removeO()
s = [sp.expand(sigu).coeff(u, i) for i in range(KS+1)]
e = sp.symbols('e%d:%d' % (K0+1, KS+1))
sig = 1 + sum(s[i]*x**-i for i in range(1, K0+1)) + sum(e[i-K0-1]*x**-i for i in range(K0+1, KS+1))
L = P/3; W = 3*(x - P) + d; T = L*W + 9*L*(L-1) + j
G = sp.expand((L-1)*sig*(T**2 + T*W + W**2) - L*T**2 - h*x**-Nh*W**2*(L + (x-P)/6))
g3 = sp.expand(G.coeff(P, 3))
Gu = sp.expand(G.subs(x, 1/u)); g3u = sp.expand(g3.subs(x, 1/u))
lo = min(t.as_coeff_exponent(u)[1] for t in sp.Add.make_args(g3u))
print("m", m, "d", d, "g3 coefficients from u^%d:" % lo, [sp.factor(g3u.coeff(u, i)) for i in range(lo, lo+4)])
ser = sp.series(Gu/g3u, u, 0, 1).removeO()
A3 = sp.expand(ser.subs(u, 1/x))
print("A3 depends on:", sorted(A3.free_symbols - {P, x, j}, key=str))
NB = int(sys.argv[6]) if len(sys.argv) > 6 else 0
if NB:
    ser2 = sp.series(Gu/g3u, u, 0, NB+1).removeO()
    for i in range(1, NB+1):
        ph = sp.expand(ser2.coeff(u, i))
        pp = sp.Poly(ph, P, j)
        print("phi_-%d: P-degree %d, j-degree %d, depends on %s" % (i, pp.degree(P), pp.degree(j),
              sorted(ph.free_symbols - {P, j}, key=str)))
