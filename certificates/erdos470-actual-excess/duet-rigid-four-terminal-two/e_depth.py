"""Weighted depth (P weight 3, Delta weight 2) at which the eliminant E = Res_j(F, Zfun) first sees the sigma tail.
Zfun from the true vector; F from the vector itself and from the models 18 x^K G_K (sigma cut after s_K, 1/H dropped).
usage: e_depth.py offsets heights K1,K2,..."""
import sys, sympy as sp
from fractions import Fraction as Fr
from runge3j import analyse
from zeroB import kappas
from t2base import buildT2
from dd_general import P, x, j, dl, masks
off = tuple(int(c) for c in sys.argv[1].split(',')); hts = tuple(int(c) for c in sys.argv[2].split('.'))
Ks = [int(k_) for k_ in sys.argv[3].split(',')]
rr, (aa, bb, cc), qq = analyse(off, hts)
k2, k1, k0, ser = kappas(rr, bb, cc)
A3 = rr['A3']; d = rr['d']; m = rr['m']
W = 3*(x - P) + d
Zf = sp.expand(W*(A3 - aa*P - bb*(x - P) - k2*j**2 - k1*j - k0) - cc*(P**2 - 3*P + j))
u = sp.Symbol('u')
sigu = sp.expand(sp.series(sp.prod(sum((u/(1+c_*u))**i for i in range(a_+1)) for c_, a_ in zip(off, hts)), u, 0, max(Ks)+1).removeO())
L = P/3; T = L*W + 9*L*(L-1) + j
def model(K):
    sK = sum(sigu.coeff(u, i)*x**(K - i) for i in range(K+1))        # x^K sigma_K
    return sp.expand(18*((L-1)*sK*(T**2 + T*W + W**2) - x**K*L*T**2))
def elim(F):
    return sp.Poly(sp.expand(sp.resultant(sp.Poly(F.subs(x, P + dl), j), sp.Poly(Zf.subs(x, P + dl), j)).as_expr()), P, dl)
dz = sp.Poly(Zf, j).degree()
def first_diff(E1, E2, depth=40):
    p1 = dict(E1.terms()); p2 = dict(E2.terms())
    M1 = max(3*a_ + 2*b_ for a_, b_ in p1); M2 = max(3*a_ + 2*b_ for a_, b_ in p2)
    assert M1 == M2, (M1, M2)
    lc1 = sum(co for (a_, b_), co in p1.items() if 3*a_ + 2*b_ == M1 and b_ == max(bb_ for (aa_, bb_) in p1 if 3*aa_ + 2*bb_ == M1))
    lc2 = sum(co for (a_, b_), co in p2.items() if 3*a_ + 2*b_ == M2 and b_ == max(bb_ for (aa_, bb_) in p2 if 3*aa_ + 2*bb_ == M2))
    out = []
    for i in range(depth):
        e1 = {b_: co/lc1 for (a_, b_), co in p1.items() if M1 - 3*a_ - 2*b_ == i}
        e2 = {b_: co/lc2 for (a_, b_), co in p2.items() if M2 - 3*a_ - 2*b_ == i}
        if e1 != e2: out.append(i)
        if len(out) >= 3: break
    return out
Xp = P + dl
Hx = sp.prod((Xp + c_)**a_ for c_, a_ in zip(off, hts))
Km = max(Ks)
EK = {K: elim(model(K)) for K in Ks}
Et = elim(buildT2(off, hts)[3])
for K in Ks:
    if K == Km: continue
    print("model K=%d vs K=%d: first differing depths %s" % (K, Km, first_diff(sp.Poly(EK[K].as_expr()*Xp**((Km - K)*dz), P, dl), EK[Km])), flush=True)
for K in Ks:
    print("vector vs model K=%d: first differing depths %s" % (K, first_diff(sp.Poly(sp.expand(Et.as_expr()*Xp**(K*dz)), P, dl),
          sp.Poly(sp.expand(EK[K].as_expr()*Hx**dz), P, dl))), flush=True)
