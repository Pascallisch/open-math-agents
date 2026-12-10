"""Terminating exact search of the free heights for R1 (DR-C1-R1-COVERAGE; E470-C1; proposed, no enumeration).
Normalized form, with p_i = x + c_i > 1, Q = t^2 + t + 1 > 0, L > 1, K = L + Delta/6 > 0, H = prod p_i^a_i:
    g(a) = (L - 1) Q sigma(a) - L t^2 - K/H(a),   sigma(a) = prod_i sum_{e<=a_i} p_i^-e,   E = 6 H g.
Face lemma: for a set F of free indices (others fixed), with u_i = p_i^-(a_i+1) and S_inf = prod p_i/(p_i - 1),
    G_F = (L - 1) Q S_inf prod_{i not in F} (1 - u_i) - L t^2   (the limit as every free height -> infinity),
    g = G_F - C_F [1 - prod_{i in F} (1 - u_i)] - K/H,  C_F = (L - 1) Q S_inf prod_{i not in F}(1 - u_i) > 0,
so g < G_F strictly whenever F is nonempty.  (a) G_F <= 0: no zero on the face (equality included).  (b) G_F > 0:
at a zero, with i* the free index maximizing u_i, G_F <= (|F| C_F + K p_i*/H_fixed) u_i*, so
p_i*^(a_i* + 1) <= (|F| C_F + K p_i*/H_fixed)/G_F: a finite bound B_i* on a_i*.  Branch on i in F and a_i in [lo_i, B_i],
fix it, recurse; depth <= |F|; F empty: exact test E = 0.  Every zero is found (in the branch i = i*)."""
from fractions import Fraction as Fr
from math import prod

def sig1(p, a): return sum(Fr(1, p**e) for e in range(a + 1))

def max_exp(p, bound):          # largest integer b with p^b <= bound (bound > 0, exact); -1 if bound < 1
    if bound < 1: return -1
    b, v = 0, 1
    while v*p <= bound: v *= p; b += 1
    return b

def zeros(ps, L, t, K, fixed, free, lo, stats=None):
    """ps: bases p_i > 1 (ints); fixed: {i: a_i}; free: tuple of indices; lo: {i: minimum height}. Returns zero list."""
    Q = t*t + t + 1
    Sinf = prod(Fr(p, p - 1) for p in ps)
    if stats is not None: stats['nodes'] = stats.get('nodes', 0) + 1
    if not free:
        a = [fixed[i] for i in range(len(ps))]
        H = prod(p**e for p, e in zip(ps, a)); S = prod(sum(p**e for e in range(ai + 1)) for p, ai in zip(ps, a))
        E = 6*(L - 1)*S*Q - 6*L*H*t*t - 6*K           # = 6 H g, exact (K may be rational)
        return [tuple(a)] if E == 0 else []
    Cf = (L - 1)*Q*Sinf*prod(1 - Fr(1, ps[i]**(fixed[i] + 1)) for i in fixed)
    GF = Cf - L*t*t
    if GF <= 0:
        if stats is not None: stats['pruned'] = stats.get('pruned', 0) + 1
        return []
    Hfix = prod(ps[i]**fixed[i] for i in fixed)
    out = set()
    for i in free:
        B = max_exp(ps[i], (len(free)*Cf + K*ps[i]/Hfix)/GF) - 1
        for ai in range(lo[i], B + 1):
            f2 = dict(fixed); f2[i] = ai
            out.update(zeros(ps, L, t, K, f2, tuple(k for k in free if k != i), lo, stats))
    return sorted(out)
