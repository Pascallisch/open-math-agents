"""Failure control with nontrivial tails. Curve C1 = {(2 s^3 + s, 2 s^2 + 1, s + 3)}: polynomial parametrisation, one
place at infinity, infinitely many integer points. With P = t^-3, s = t^-1 (c + s1 t + ...), c^3 = 1/2. The search of
b23j.py (weight <= Wmax, no negative powers) must find no bounded function with a nonzero tail; this time the branch has
nonzero higher coefficients, so the tail test is exercised."""
import sys, sympy as sp
from fractions import Fraction as Fr
w0 = Fr(1, 2); Wmax = int(sys.argv[1]) if len(sys.argv) > 1 else 12; NT = Wmax + 10
Z3 = (Fr(0),)*3
def kmul(u, v):
    r = [Fr(0)]*5
    for i in range(3):
        for k in range(3): r[i+k] += u[i]*v[k]
    return (r[0] + w0*r[3], r[1] + w0*r[4], r[2])
def kadd(u, v): return tuple(u[q] + v[q] for q in range(3))
def ksc(a, u): return tuple(a*u[q] for q in range(3))
def kinv(u):
    M = sp.Matrix([[kmul(u, e)[r] for e in ((1,0,0),(0,1,0),(0,0,1))] for r in range(3)])
    sol = M.LUsolve(sp.Matrix([1, 0, 0]))
    return tuple(Fr(int(sp.fraction(x)[0]), int(sp.fraction(x)[1])) for x in sol)
def smul(a, b):
    r = [Z3]*NT
    for i in range(NT):
        if a[i] == Z3: continue
        for k in range(NT - i):
            if b[k] != Z3: r[i+k] = kadd(r[i+k], kmul(a[i], b[k]))
    return r
one = [(Fr(1), Fr(0), Fr(0))] + [Z3]*(NT-1)
def pw(s_, e):
    out = one
    for _ in range(e): out = smul(out, s_)
    return out
# s = t^-1 sig, 2 s^3 + s = t^-3  <=>  2 sig^3 + t^2 sig = 1
sig = [(Fr(0), Fr(1), Fr(0))] + [Z3]*(NT-1)
for i in range(1, NT):
    s3 = pw(sig, 3)
    res = ksc(Fr(2), s3[i])
    if i >= 2: res = kadd(res, sig[i-2])
    der = ksc(Fr(6), kmul(sig[0], sig[0]))
    sig[i] = kadd(sig[i], ksc(-1, kmul(res, kinv(der))))
chk = kadd(ksc(Fr(2), pw(sig, 3)[NT-1]), sig[NT-3])
# Delta = 2 s^2 + 1 = t^-2 (2 sig^2 + t^2), j = s + 3 = t^-1 (sig + 3 t)
s2 = pw(sig, 2)
u = [kadd(ksc(Fr(2), s2[i]), (Fr(1), Fr(0), Fr(0)) if i == 2 else Z3) for i in range(NT)]
v = [kadd(sig[i], (Fr(3), Fr(0), Fr(0)) if i == 1 else Z3) for i in range(NT)]
nontriv = sum(1 for i in range(1, NT) if u[i] != Z3) + sum(1 for i in range(1, NT) if v[i] != Z3)
mons = [(a, b, e) for a in range(Wmax//3 + 1) for b in range(Wmax//2 + 1) for e in range(Wmax + 1) if 3*a + 2*b + e <= Wmax]
cols = [smul(pw(u, b), pw(v, e)) for (a, b, e) in mons]
rows = []
for kneg in range(1, Wmax + 1):
    for r in range(3):
        rows.append([(cols[ci][3*m[0] + 2*m[1] + m[2] - kneg][r] if 3*m[0] + 2*m[1] + m[2] - kneg >= 0 else 0) for ci, m in enumerate(mons)])
ns = sp.Matrix(rows).nullspace()
nonconst = 0
for vec in ns:
    for k in range(1, NT - Wmax):
        acc = [Fr(0)]*3
        for ci, m in enumerate(mons):
            if vec[ci] != 0:
                q = Fr(int(sp.fraction(vec[ci])[0]), int(sp.fraction(vec[ci])[1]))
                cf = cols[ci][3*m[0] + 2*m[1] + m[2] + k]
                for r in range(3): acc[r] += q*cf[r]
        if any(acc): nonconst += 1; break
print("control curve (2s^3+s, 2s^2+1, s+3): nonzero branch coefficients beyond the leading one:", nontriv,
      "| monomials", len(mons), "nullspace dim", len(ns), "vectors with nonzero tail:", nonconst, "->",
      "method correctly finds no R" if nonconst == 0 else "UNSOUND")
