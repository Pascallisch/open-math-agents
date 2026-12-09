"""Terminal exponent two, positive ratio, branch parametrised by its slope lam (j = j(lam)).
Q = A3 - a P - b Delta - c Y is bounded on the branch; its limit Q0 is a rational function of lam."""
import sys, sympy as sp
from t2base import buildT2
from dd_general import P, x, j, dl
lam = sp.Symbol('lam')
K = sp.QQ.frac_field(lam)
def jof(m):
    return (m - 81*lam**3)/(9*lam*(1+lam))
def todict(expr, m):
    """polynomial in P, dl (coefficients may involve j) -> {(a,b): K element} with j = j(lam)"""
    pe = sp.Poly(sp.expand(expr), P, dl, j)
    jl = K.from_sympy(jof(m))
    out = {}
    for (a, b, e), c in pe.terms():
        out[(a, b)] = out.get((a, b), K.zero) + K.from_sympy(c) * jl**e
    return {k: v for k, v in out.items() if v != K.zero}
def smul(u, v, N):
    w = [K.zero]*(N+1)
    for i, a in enumerate(u[:N+1]):
        if a == K.zero: continue
        for k, b in enumerate(v[:N+1-i]):
            w[i+k] += a*b
    return w
def on_branch(dct, mus, N):
    """s^D * expr(P=1/s, Delta=lam/s+sum mu_i s^i) as series to order N; returns D, series."""
    D = max(a+b for a, b in dct)
    wser = [K.from_sympy(lam)] + list(mus) + [K.zero]*(N+1)
    wser = wser[:N+1]
    pw = [[K.one] + [K.zero]*N]
    maxb = max(b for a, b in dct)
    for _ in range(maxb):
        pw.append(smul(pw[-1], wser, N))
    out = [K.zero]*(N+1)
    for (a, b), c in dct.items():
        sh = D - a - b
        for i in range(N+1-sh):
            out[i+sh] += c*pw[b][i]
    return D, out
def branch(Fdct, Kord):
    mus = []
    for k in range(Kord+1):
        # coefficient of s^(k+1) is affine in mu_k
        D, s0 = on_branch(Fdct, mus + [K.zero], k+1)
        D, s1 = on_branch(Fdct, mus + [K.one], k+1)
        a1 = s1[k+1] - s0[k+1]; a0 = s0[k+1]
        assert s0[0] == K.zero
        mus.append(-a0/a1)
    return mus
def sdiv(u, v, N):
    q = []
    for i in range(N+1):
        t = u[i] - sum((q[k]*v[i-k] for k in range(i)), K.zero)
        q.append(t/v[0])
    return q
def run(off, hts):
    k, h, m, F = buildT2(off, hts); d = 9 - k
    Fdct = todict(F.subs(x, P + dl), m)
    mus = branch(Fdct, 3)
    FP = sp.Poly(F, P); c3 = sp.Poly(FP.coeff_monomial(P**3), x)
    n = c3.degree() - 1
    assert n == sum(hts) - 2 and c3.LC() == 2*(m+81)
    Fx = sp.Poly(F, x, domain=sp.QQ[P, j])
    A3, B = sp.div(Fx, sp.Poly(c3.as_expr(), x, domain=sp.QQ[P, j]))
    A3 = sp.expand(A3.as_expr()); B = sp.expand(B.as_expr())
    assert sp.expand(A3*c3.as_expr() + B - F) == 0
    DB, sB = on_branch(todict(B.subs(x, P + dl), m), mus, 3)
    Dc, sc = on_branch(todict(c3.as_expr().subs(x, P + dl), m), mus, 3)
    assert DB - Dc == 1
    q = sdiv(sB, sc, 2)
    alpha1, alpha0 = -q[0], -q[1]
    DW, sW = on_branch(todict(3*dl + d, m), mus, 2)
    DN, sN = on_branch(todict(P**2 - 3*P + j, m), mus, 2)
    y = sdiv(sN, sW, 2)          # Y = y[0] P + y[1] + ...
    y1, y0 = y[0], y[1]
    # a + b lam + c y1 = alpha1 must hold for the Q-valued a, b, c at each fixed j: solve in Q(j)(lam).
    return dict(k=k, h=h, m=m, n=n, d=d, mus=mus, alpha1=alpha1, alpha0=alpha0, y1=y1, y0=y0, A3=A3)
if __name__ == "__main__":
    off = tuple(int(c) for c in sys.argv[1].split(',')); hts = tuple(int(c) for c in sys.argv[2])
    r = run(off, hts)
    for key in ['m', 'n']:
        print(key, r[key])
    for key in ['alpha1', 'alpha0', 'y1', 'y0']:
        print(key, sp.factor(K.to_sympy(r[key])))
    print('mu0', sp.factor(K.to_sympy(r['mus'][0])))
