"""A3 = polynomial part (in x) of F/c3 = G/g3, with sigma = S/H = 1 + sum s_k x^-k symbolic
and the 1/H term written h x^-Nh.  Shows which s_k (and whether h) enter A3."""
import sys, sympy as sp
P, x, j, d, u, h = sp.symbols('P x j d u h')
KS = int(sys.argv[1]); Nh = int(sys.argv[2])
s = sp.symbols('s1:%d' % (KS+1))
L = P/3; W = 3*(x - P) + d; T = L*W + 9*L*(L-1) + j
sig = 1 + sum(s[k]*x**-(k+1) for k in range(KS))
G = sp.expand((L-1)*sig*(T**2 + T*W + W**2) - L*T**2 - h*x**-Nh*W**2*(L + (x-P)/6))
g3 = sp.expand(G.coeff(P, 3))
# Laurent in u = 1/x
Gu = sp.expand(G.subs(x, 1/u)); g3u = sp.expand(g3.subs(x, 1/u))
print("g3 lowest u-orders:", [sp.factor(g3u.coeff(u, e)) for e in range(-2, 3)])
M = 8
ser = sp.series(Gu/g3u, u, 0, 1).removeO()     # polynomial part: u^-3..u^0
A3 = sp.expand(ser.subs(u, 1/x))
fs = sorted(A3.free_symbols - {P, x, j}, key=str)
print("A3 depends on:", fs)
