"""Finite class check for the uniform theorem (terminal singleton, all early heights).
Omega = h^3 - 2hk u4 - 3h u5 + k^2 u5 + 3 u4^2 decides the main step (rho_1 = 54 Omega/m^2, valid for n >= 3);
when Omega = 0, Psi (below) decides the next-order step (valid for n >= 4). u_i = [X^i] prod_i sum_{r<=a_i} (x+c_i)^(-r)."""
import sympy as sp, re, glob
from itertools import product
from fractions import Fraction as Fr
X = sp.Symbol('X')
OFFS = [(2, 4, 8), (-2, 2, 4), (-2, 2, 8), (-2, 4, 8)]
def useries(off, hts, depth):
    T = 1
    for c, a in zip(off, hts):
        T *= sum((X/(1 + c*X))**r for r in range(a+1))
    s = sp.expand(sp.series(T, X, 0, depth+1).removeO())
    return [Fr(int(s.coeff(X, t)) if t else 1) for t in range(depth+1)]
def omega_psi(off, hts):
    u = useries(off, hts, 6)
    assert u[1] == 3
    k, h, u4, u5, u6 = u[2], u[3], u[4], u[5], u[6]
    m = 3*h - k*k
    Om = h**3 - 2*h*k*u4 - 3*h*u5 + k*k*u5 + 3*u4**2
    Psi = (-k**9 - 4*k**7*m + 27*k**6*u4 - 6*k**5*m**2 + 72*k**4*m*u4 - 4*k**3*m**3 - 243*k**3*u4**2
           + 63*k**2*m**2*u4 - k*m**4 - 324*k*m*u4**2 + 18*m**3*u4 - 81*m**2*u6 + 729*u4**3)
    return k, h, m, Om, Psi
main_bad, degen, degen_bad = [], [], []
for off in OFFS:
    for hts in product(range(1, 6), repeat=3):
        k, h, m, Om, Psi = omega_psi(off, hts)
        assert m > 0
        if Om == 0:
            degen.append((off, hts))
for off, hts in degen:
    # refine to min(a, 6): each height 5 may stand for 5 or for >= 6
    for ext in product(*[(a,) if a < 5 else (5, 6) for a in hts]):
        k, h, m, Om, Psi = omega_psi(off, ext)
        assert Om == 0
        if Psi == 0: degen_bad.append((off, ext))
print("classes (heights capped at 5): %d; Omega = 0 in %d:" % (4*125, len(degen)), degen)
print("refined classes with Omega = Psi = 0:", degen_bad)
# cross-check against the exact runs (n >= 3): rho_1 = 54 Omega / m^2; next-order exactly when Omega = 0
rows = {}
pat = re.compile(r"^\((-?\d+), (-?\d+), (-?\d+)\)\s+\((\d+), (\d+), (\d+)\) m=\s*(\d+) n=\s*(\d+)\s+(?:(main|next-order)\s+)?(.*?);")
for f in ["run_all_h4.out"] + sorted(glob.glob("run_h5b_*.out") + glob.glob("run_h6_*.out") + glob.glob("run_h7_*.out") + glob.glob("run_h8_*.out")):
    for line in open(f):
        g = pat.match(line)
        if g:
            g = g.groups(); rows[(tuple(map(int, g[0:3])), tuple(map(int, g[3:6])))] = (int(g[6]), int(g[7]), g[8] or "main", g[9])
agree = disagree = small = 0
for (off, hts), (m_run, n, kind, rest) in rows.items():
    if n < 3: small += 1; continue
    k, h, m, Om, Psi = omega_psi(off, tuple(min(a, 6) for a in hts))
    assert m == m_run
    if kind == "main":
        rho = sp.Rational(rest.split("rho=")[1].split()[0].replace("*j", "")) if "*j" in rest else None
        ok = rho is not None and Om != 0 and rho == sp.Rational(54*Om.numerator, (m*m)*Om.denominator)
    else:
        ok = Om == 0
    agree += ok; disagree += (not ok)
    if not ok: print("DISAGREE", off, hts, kind, rest, Om)
print("exact runs with n >= 3: %d agree, %d disagree; %d runs with n <= 2 not compared" % (agree, disagree, small))
