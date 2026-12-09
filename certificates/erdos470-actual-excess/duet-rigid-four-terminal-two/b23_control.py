"""Failure control for the branch-local search. Curve C0 = {(P, Delta, j) = (2 s^3, 2 s^2, s)}: one place at infinity
and infinitely many integer points (every integer s). Its branch in t = P^(-1/3): P = t^-3, Delta = 2^(1/3) t^-2,
j = 2^(-1/3) t^-1, with c = 2^(1/3), c^3 = 2. The same linear algebra as b23j.py (monomials of weight <= Wmax, no
negative powers of t) must find only functions with zero tail (constants plus multiples of the curve's equations);
if it found a bounded R with a nonzero tail the method would be unsound."""
import sys, sympy as sp
from fractions import Fraction as Fr
w0 = Fr(2); Wmax = int(sys.argv[1]) if len(sys.argv) > 1 else 12; NT = Wmax + 8
Z3 = (Fr(0),)*3
def kmul(u, v):
    r = [Fr(0)]*5
    for i in range(3):
        for k in range(3): r[i+k] += u[i]*v[k]
    return (r[0] + w0*r[3], r[1] + w0*r[4], r[2])
c = (Fr(0), Fr(1), Fr(0)); cinv = (Fr(0), Fr(0), Fr(1, 2))     # 1/c = c^2/2
assert kmul(c, cinv) == (1, 0, 0)
u = [c] + [Z3]*(NT-1)          # Delta = t^-2 u
v = [cinv] + [Z3]*(NT-1)       # j = t^-1 v
def smul(a, b):
    r = [Z3]*NT
    for i in range(NT):
        for k in range(NT - i):
            x_ = kmul(a[i], b[k]); r[i+k] = tuple(r[i+k][q] + x_[q] for q in range(3))
    return r
one = [(Fr(1), Fr(0), Fr(0))] + [Z3]*(NT-1)
def pw(s_, e):
    out = one
    for _ in range(e): out = smul(out, s_)
    return out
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
print("control curve (2s^3, 2s^2, s): monomials", len(mons), "nullspace dim", len(ns),
      "vectors with nonzero tail:", nonconst, "->", "method correctly finds no R" if nonconst == 0 else "UNSOUND")
