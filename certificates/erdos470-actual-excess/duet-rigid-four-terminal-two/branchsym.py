"""Read window of the positive-ratio branch of G = 0 (P = 1/w -> oo, Delta = lam P + mu0 + mu1 w + ..., j = j(lam)),
at a fixed rational lam.  sigma: true s_1..s_K0 of the vector, free symbols e_k for K0 < k <= KS; the 1/H
term as h x^-Nh.  Prints which tail symbols enter mu_0..mu_M (truncated series arithmetic in w)."""
import sys, sympy as sp
from dd_general import masks
u, h, w = sp.symbols('u h w')
off = tuple(int(c) for c in sys.argv[1].split(',')); hts = tuple(int(c) for c in sys.argv[2].split('.'))
K0 = int(sys.argv[3]); KS = int(sys.argv[4]); Nh = int(sys.argv[5]); M = int(sys.argv[6])
lam = sp.Rational(sys.argv[7]) if len(sys.argv) > 7 else sp.Rational(7, 5)
k, hh, m = masks(off, hts); d = 9 - k
sigu = sp.series(sp.prod(sum((u/(1+c*u))**i for i in range(a+1)) for c, a in zip(off, hts)), u, 0, KS+1).removeO()
s = [sp.expand(sigu).coeff(u, i) for i in range(KS+1)]
e = sp.symbols('e%d:%d' % (K0+1, KS+1))
coef = [sp.Integer(1)] + [s[i] for i in range(1, K0+1)] + list(e)
jl = (m - 81*lam**3)/(9*lam*(1+lam))
mus = sp.symbols('mu0:%d' % (M+1))
NN = M + 6          # keep w^0 .. w^(NN-1) after multiplying by w^5
def tr(p, n=NN+6): return sp.expand(sum(sp.expand(p).coeff(w, i)*w**i for i in range(n)))
def mul(a, b, n=NN+6): return tr(sp.expand(a*b), n)
X = (1 + lam) + sum(mus[i]*w**(i+1) for i in range(M+1))
# 1/X as truncated series
x0 = 1 + lam; r = (X - x0)/x0; invX = 0; t = sp.Integer(1)
for i in range(NN+6): invX += (-1)**i*t; t = mul(t, r)
invX = tr(invX/x0)
# everything times w^5: L = 1/(3w), W = (3(X-1) + d w)/w, T = (L W + 9 L (L-1)) + jl
# use scaled quantities: Lw = w L = 1/3, Ww = w W, Tw2 = w^2 T
Lw = sp.Rational(1, 3); Ww = 3*(X - 1) + d*w
Tw2 = tr(Lw*Ww + 9*Lw*(Lw - w) + jl*w**2)
# sigma = sum coef_i (w/X)^i
sig = 0; p = sp.Integer(1); q = tr(w*invX)
for i in range(len(coef)):
    sig += coef[i]*p; p = mul(p, q)
sig = tr(sig)
# w^5 [(L-1) sig (T^2 + T W + W^2) - L T^2 - h (w/X)^Nh W^2 (L + Delta/6)]
# (L-1) = (Lw - w)/w ; T^2 = Tw2^2/w^4 ; T W = Tw2 Ww / w^3 ; W^2 = Ww^2/w^2 ; Delta = (X - 1)/w
A = mul(sig, tr(Tw2**2 + w*Tw2*Ww + w**2*Ww**2))
G = mul((Lw - w), A) - mul(Lw, tr(Tw2**2))
hq = sp.Integer(1)
for _ in range(Nh): hq = mul(hq, q)
G = tr(G - h*mul(hq, mul(tr(Ww**2*w**2), tr(Lw + (X - 1)/6))))
print("w^0 coefficient:", sp.factor(G.coeff(w, 0)))
sol = {}
co = [sp.expand(G.coeff(w, i)) for i in range(NN+4)]
print("orders:", [(i, "zero" if c == 0 else sorted(c.free_symbols, key=str)) for i, c in enumerate(co)])
o = next(i for i, c in enumerate(co) if mus[0] in c.free_symbols)
print("mu0 first enters at w^%d" % o)
for i in range(M+1):
    ci = sp.expand(co[o+i].subs(sol))
    mu = mus[i]
    a1 = sp.diff(ci, mu); a0 = sp.expand(ci - a1*mu)
    assert sp.diff(a1, mu) == 0 and a1 != 0, (i, a1)
    val = sp.factor(-a0/a1); sol[mu] = val
    print("mu%d depends on:" % i, sorted(val.free_symbols, key=str), "value at e=h=0:", val.subs({**{ee: 0 for ee in e}, h: 0}), flush=True)
