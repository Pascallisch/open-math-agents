"""Branch-local Runge search at z = kappa0, fast arithmetic in Q(c), c^3 = w0 (rational).
Branch: P = t^-3, Delta = t^-2 (c + d1 t + ...), j = t^-1 (j0 + j1 t + ...) on {F = 0, E11 = 0} (j from F).
Search R(P, Delta, j) in Q[P, Delta, j] with weight (3, 2, 1) <= Wmax, no negative powers of t, nonconstant tail."""
import sys, time, sympy as sp
from fractions import Fraction as Fr
T0 = time.time()
exec(open('zero_elim.py').read().split("pts = {mon")[0])
fl = sp.factor_list(E.as_expr())
big = max([fac for fac, mult in fl[1]], key=lambda f_: sp.Poly(f_, P, dl).total_degree())
G = sp.Poly(big, P, dl); gpts = {mon: Fr(int(sp.fraction(co)[0]), int(sp.fraction(co)[1])) for mon, co in G.terms()}
Mmax = max(3*a + 2*b for a, b in gpts)
S = [mon for mon in gpts if 3*mon[0] + 2*mon[1] == Mmax]
# edge: sum co c^b ; assume of the form A c^(b0+3) + B c^b0 -> c^3 = -B/A
bs = sorted(set(b for a, b in S))
assert len(S) == 2 and bs[1] - bs[0] == 3, S
A = [gpts[m] for m in S if m[1] == bs[1]][0]; B = [gpts[m] for m in S if m[1] == bs[0]][0]
w0 = -B/A
print("c^3 =", w0, float(w0), "[%.0fs]" % (time.time() - T0), flush=True)
Z3 = (Fr(0), Fr(0), Fr(0))
def kmul(u, v):
    r = [Fr(0)]*5
    for i in range(3):
        if u[i] == 0: continue
        for k in range(3): r[i+k] += u[i]*v[k]
    return (r[0] + w0*r[3], r[1] + w0*r[4], r[2])
def kadd(u, v): return (u[0]+v[0], u[1]+v[1], u[2]+v[2])
def ksc(s, u): return (s*u[0], s*u[1], s*u[2])
def kinv(u):
    # solve u*v = 1 via linear algebra on 3x3
    M = sp.Matrix([[kmul(u, e)[r] for e in ((1,0,0),(0,1,0),(0,0,1))] for r in range(3)])
    sol = M.LUsolve(sp.Matrix([1, 0, 0]))
    return tuple(Fr(int(sp.fraction(s_)[0]), int(sp.fraction(s_)[1])) for s_ in sol)
NT = int(sys.argv[3])
def smul(a, b):   # truncated series, lists of K-elements, length NT
    r = [Z3]*NT
    for i, ai in enumerate(a):
        if ai == Z3: continue
        for k in range(NT - i):
            if b[k] != Z3: r[i+k] = kadd(r[i+k], kmul(ai, b[k]))
    return r
def spow_cache(base):
    cache = {0: [(Fr(1), Fr(0), Fr(0))] + [Z3]*(NT-1)}
    def p(e):
        if e not in cache: cache[e] = smul(p(e-1), base)
        return cache[e]
    return p
# Delta branch: u = c + d1 t + ..., E11 t^Mmax = sum co t^(Mmax-3a-2b) u^b
u = [(Fr(0), Fr(1), Fr(0))] + [Z3]*(NT-1)
for i in range(1, NT):
    # evaluate residual with d_i = 0 and derivative numerically: coefficient i is linear in d_i
    pw = spow_cache(u)
    def coeff_at(i_):
        tot = Z3
        for (a, b), co in gpts.items():
            sh = Mmax - 3*a - 2*b
            if sh <= i_: tot = kadd(tot, ksc(co, pw(b)[i_ - sh]))
        return tot
    r0 = coeff_at(i)
    # derivative wrt d_i: sum co * b * c^(b-1) for edge terms (sh = 0)
    der = Z3
    for (a, b), co in gpts.items():
        if Mmax - 3*a - 2*b == 0 and b > 0:
            cpow = (Fr(1), Fr(0), Fr(0))
            for _ in range(b-1): cpow = kmul(cpow, (Fr(0), Fr(1), Fr(0)))
            der = kadd(der, ksc(co*b, cpow))
    u[i] = ksc(-1, kmul(r0, kinv(der)))
print("Delta branch done [%.0fs]" % (time.time() - T0), flush=True)
pickle_out = (w0, u)
import pickle; pickle.dump(pickle_out, open('b23_u_%s_%s.pkl' % (sys.argv[1], sys.argv[2]), 'wb'))
