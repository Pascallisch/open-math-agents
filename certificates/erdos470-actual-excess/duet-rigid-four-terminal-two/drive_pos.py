"""Positive-ratio step for terminal exponent two over a list of height vectors.
For each vector: Q0's lam and lam^2 coordinates (rational functions of j); integer j >= 12 where both vanish;
integer j >= 12 where a denominator vanishes or the data fail to reduce; reducible cubics g_j."""
import sys, sympy as sp
from itertools import product
from runge3 import run, K, lam
from runge3j import make, QJ
from dd_general import j, OFFS
def int_roots(poly_expr, lo=12):
    p = sp.Poly(sp.expand(poly_expr), j)
    if p.is_zero: return 'ALL'
    return sorted(r for r in sp.roots(p, filter='Z') if r >= lo) if p.degree() > 0 else []
def reducible_js(m):
    out = []
    for q in [1, 3, 9, 27, 81]:
        for p in sp.divisors(m):
            if p > q and sp.gcd(p, q) == 1:
                num = 81*p**3 + m*q**3; den = 9*p*q*(p-q)
                if num % den == 0 and num//den >= 12: out.append((num//den, sp.Rational(-p, q)))
    return out
def analyse(off, hts):
    r = run(off, hts)
    m = r['m']; g, red, coords = make(m)
    bad = set()
    # lam-denominators of the branch data must be coprime to g_j
    for key in ['alpha1', 'alpha0', 'y1', 'y0']:
        D = sp.fraction(sp.together(sp.factor(K.to_sympy(r[key]))))[1]
        res = sp.resultant(sp.Poly(D, lam), sp.Poly(81*lam**3 + 9*j*lam**2 + 9*j*lam - m, lam))
        for z in int_roots(res): bad.add(('den-'+key, z))
    D = sp.fraction(sp.together(sp.factor(K.to_sympy(r['mus'][0]))))[1]
    res = sp.resultant(sp.Poly(D, lam), sp.Poly(81*lam**3 + 9*j*lam**2 + 9*j*lam - m, lam))
    for z in int_roots(res): bad.add(('den-mu0', z))
    al1 = red(r['alpha1']); al0 = red(r['alpha0']); y1 = red(r['y1']); y0 = red(r['y0']); mu0 = red(r['mus'][0])
    one = sp.Poly(1, lam, domain=QJ); l1 = sp.Poly(lam, lam, domain=QJ)
    M = sp.Matrix([coords(one), coords(l1), coords(y1)]).T
    detM = sp.factor(M.det())
    for z in int_roots(sp.fraction(sp.together(detM))[0]): bad.add(('detM', z))
    sol = M.LUsolve(sp.Matrix(coords(al1)))
    a, b, c = [sp.factor(v) for v in sol]
    for v in (a, b, c):
        for z in int_roots(sp.fraction(sp.together(v))[1]): bad.add(('den-abc', z))
    Q0 = (al0 - sp.Poly(b, lam, domain=QJ)*mu0 - sp.Poly(c, lam, domain=QJ)*y0).rem(g)
    q = coords(Q0)
    N1, D1 = sp.fraction(sp.together(q[1])); N2, D2 = sp.fraction(sp.together(q[2]))
    for z in int_roots(D1*D2): bad.add(('den-Q0', z))
    G = sp.gcd(sp.Poly(N1, j), sp.Poly(N2, j))
    common = int_roots(G.as_expr()) if G.degree() > 0 else []
    lead = sp.factor(sp.fraction(sp.together(a))[0])
    return dict(m=m, n=r['n'], q1=N1, q2=N2, gcd=G.as_expr(), common=common, bad=sorted(bad), red=reducible_js(m), lead=lead)
if __name__ == "__main__":
    mode = sys.argv[1]
    part, nparts = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)
    if mode == 'single':
        HTS = [(1,1,1), (2,1,1), (1,2,1), (1,1,2)]
    else:
        H = int(mode); HTS = [hh for hh in product(range(1, H+1), repeat=3) if max(hh) == H]
    cases = [(o, hh) for o in OFFS for hh in HTS]
    for i, (o, hh) in enumerate(cases):
        if i % nparts != part: continue
        R = analyse(o, hh)
        print(o, hh, "m=%d n=%d" % (R['m'], R['n']), "deg q1,q2 = %d,%d" % (sp.Poly(R['q1'], j).degree(), sp.Poly(R['q2'], j).degree()),
              "gcd", R['gcd'], "common int j>=12:", R['common'], "bad:", R['bad'], "reducible g_j:", R['red'], "a numerator:", R['lead'])
        sys.stdout.flush()
