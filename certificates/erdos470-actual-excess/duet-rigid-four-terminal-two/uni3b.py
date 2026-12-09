"""Uniform-in-height check 3, polynomial form. sigma = S/H = sum_t s_t x^-t; keep t <= r. Then
G_r = (L-1)(x^r sigma_r)(T^2 + T W + W^2) - x^r L T^2 is a polynomial in D on the curve
P = al D^2 + be D + ga, j = j1 D + j0, of degree 10 + 2r. x^r F/(18H) - G_r has relative depth >= min(2r + 2, 2n + 10),
so the coefficients of G_r at depths 0 .. K-1 with K = min(2r + 2, 12) are exact for every vector with n >= 1 whose
capped heights min(a_i, r) agree. They depend on the offsets, d = 9 - k (k from masks, which see min(a, 3)) and the
capped heights. Usage: uni3b.py offsets capped_heights r"""
import sys, time, sympy as sp
from dd_general import masks
off = tuple(int(c) for c in sys.argv[1].split(',')); caps = tuple(int(c) for c in sys.argv[2]); r = int(sys.argv[3])
T0 = time.time()
k, h, m = masks(off, caps); d = 9 - k
u = sp.Symbol('u')
sig = sp.prod([sum((u/(1 + c*u))**t for t in range(a + 1)) for c, a in zip(off, caps)])
st = sp.Poly(sp.series(sig, u, 0, r + 1).removeO(), u)
D, al, be, ga, j1, j0, s = sp.symbols('D al be ga j1 j0 s')
P = al*D**2 + be*D + ga; x = P + D; L = P/3; W = 3*D + d
T = L*W + 9*L*(L - 1) + j1*D + j0
xs = sum(st.coeff_monomial(u**t)*x**(r - t) for t in range(r + 1))
G = sp.Poly(sp.expand((L - 1)*xs*(T**2 + T*W + W**2) - x**r*L*T**2), D)
top = 10 + 2*r
assert G.degree() <= top
K = min(2*r + 2, 12)
eqs = [sp.expand(G.coeff_monomial(D**(top - dep))) for dep in range(K)]
Gb = sp.groebner(eqs + [s*al - 1], s, j0, ga, be, j1, al, order='grevlex')
ok = Gb.exprs == [1]
print(off, caps, "r", r, "depths", K, "d", d, "inconsistent:", ok, "" if ok else Gb.exprs[:3], "[%.0fs]" % (time.time() - T0), flush=True)
