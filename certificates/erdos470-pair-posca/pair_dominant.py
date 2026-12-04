"""Two comparably sized dominant prime powers in A*sigma(U) = B*U + C  (default: E=150 witness, 48 sigma(U) = 55 U + 25).

Scope: U = x*y*h, x = p^a, y = q^b, p < q primes, gcd(h, pq) = 1, and BOTH x >= h and y >= h
(two dominant prime powers; no single one need dominate the rest, so the 137-dominance reduction
does not apply). Any exponents a, b >= 1 within the stated ranges; h arbitrary.

Identity (exact). Put s = sigma(h), M = p x + q y - 1 and D = A s p q - B (p-1)(q-1) h. Multiplying
A s sigma(x) sigma(y) = B x y h + C by (p-1)(q-1):
    D x y = A s M + C (p-1)(q-1).                                             (1)
Every unitary divisor h is strictly deficient (A s < B h), else A sigma(U) - B U >= B h (sigma(xy) - xy) > C.
With h <= lam*min(x, y) this gives  0 < D < lam*B (p+q) + C (p-1)(q-1)/(x y).     (2)
(1) says A M | D x y - C (p-1)(q-1): at most one residue class of D modulo A M / g, g = gcd(xy, AM).
Then  s = (D x y - C (p-1)(q-1)) / (A M),  h = (A s p q - D) / (B (p-1)(q-1))   (terminal inversion).

  python3 pair_dominant.py search PMAX XDIG [LDIG [A B C]]   p,q allowed <= PMAX, x,y <= 10^XDIG, h <= 10^LDIG*min(x,y)
  python3 pair_dominant.py control
"""
import sys
from math import gcd, prod, isqrt
from sympy import primerange, factorint, divisor_sigma

def allowed_primes(PMAX):
    # E=150 witness restrictions: odd, coprime to 165, primes <= 150 only 67, 73, 107, 137
    return [67, 73, 107, 137] + list(primerange(151, PMAX + 1))

def candidates(A, B, C, p, q, x, y, lam=1):
    """All (D, s, h) with integers satisfying (1),(2) and h <= lam*min(x,y). Exact."""
    M = p * x + q * y - 1
    P1 = (p - 1) * (q - 1)
    Dmax = lam * B * (p + q) + (C * P1) // (x * y) + 1
    AM = A * M
    xy = x * y
    g = gcd(xy, AM)
    if (C * P1) % g: return []
    mod = AM // g
    D0 = (C * P1 // g) * pow(xy // g, -1, mod) % mod if mod > 1 else 0
    out = []
    D = D0 if D0 > 0 else mod
    while D <= Dmax:
        num = D * xy - C * P1
        if num > 0 and num % AM == 0:
            s = num // AM
            hn = A * s * p * q - D
            if hn > 0 and hn % (B * P1) == 0:
                h = hn // (B * P1)
                if h <= lam * min(x, y):
                    out.append((D, s, h))
        D += mod
    return out

def check_h(h, s, p, q, A, B, C, x, y, allowed_small, factor_limit=10**40):
    """Classify a terminal candidate: 'SOLUTION', 'excluded:<reason>', or 'UNRESOLVED'."""
    if h % 2 == 0: return 'excluded:even'
    if gcd(h, p * q) != 1: return 'excluded:gcd(h,pq)>1'
    for r in (primerange(2, 151) if allowed_small is not None else ()):
        if h % r == 0 and r not in allowed_small: return f'excluded:prime {r} | h'
    if A * s >= B * h: return 'excluded:h not deficient'
    if h <= factor_limit:
        if int(divisor_sigma(h)) != s: return 'excluded:sigma(h) != s'
        U = x * y * h
        assert A * int(divisor_sigma(U)) == B * U + C
        return 'SOLUTION'
    return 'UNRESOLVED'

def search(PMAX, XDIG, A=48, B=55, C=25, lam=1, primes=None, hmin_rank=20, log=print, allowed_small=frozenset({67, 73, 107, 137}), hmin_override=None):
    P = primes or allowed_primes(PMAX)
    XMAX = 10 ** XDIG
    res, tested = [], 0
    for i, p in enumerate(P):
        for q in P[i + 1:]:
            rest = [r for r in P if r not in (p, q)]
            hmin = prod(rest[:hmin_rank]) if hmin_rank else 1
            if hmin_override: hmin = hmin_override
            x = p
            while x * lam < hmin: x *= p
            while x <= XMAX:
                y = q
                while y * lam < hmin: y *= q
                while y <= XMAX:
                    tested += 1
                    for D, s, h in candidates(A, B, C, p, q, x, y, lam):
                        if h < hmin: verdict = 'excluded:h below rank bound'
                        else: verdict = check_h(h, s, p, q, A, B, C, x, y, allowed_small)
                        res.append((p, q, x, y, D, s, h, verdict))
                        log(f"CAND p={p} q={q} a={x.bit_length()} b={y.bit_length()} D={D} h={h} verdict={verdict}")
                    y *= q
                x *= p
        log(f"PROGRESS p={p} done (all q>p in set), (x,y)_tested_so_far={tested}")
    return res, tested

def control():
    # Plant U = 3^a 7^b h with small h, then pick (A,B,C) so that A sigma(U) = B U + C exactly.
    from sympy import divisor_sigma
    ok = 0
    for (p, a, q, b, h, lam) in [(3, 7, 7, 5, 5 * 11 * 13, 1), (67, 3, 73, 3, 151 * 157, 1), (5, 9, 13, 6, 7 * 11 * 17 * 19, 1),
                                 (67, 2, 73, 2, 151 * 157, 10)]:   # last: h > min(x,y), needs lam = 10
        x, y = p ** a, q ** b
        U = x * y * h; S = int(divisor_sigma(U))
        A = 10 ** 6; B = A * S // U; C = A * S - B * U
        assert C > 0 and h <= lam * min(x, y)
        found = [c for c in candidates(A, B, C, p, q, x, y, lam)]
        rec = [c for c in found if c[2] == h and c[1] == int(divisor_sigma(h))]
        print(f"control U={p}^{a}*{q}^{b}*{h} lam={lam} A={A} B={B} C={C} candidates={found} recovered={bool(rec)}")
        assert rec
        # and through the full search loop over a small prime set
        res, t = search(0, len(str(max(x, y))), A, B, C, lam, primes=[p, q], hmin_rank=0, log=lambda *_: None, allowed_small=None, hmin_override=h)  # x, y >= h/lam is the scope; small x would only slow the loop
        assert any(r[2] == x and r[3] == y and r[6] == h and r[7] == 'SOLUTION' for r in res), res
        print(f"  full-loop recovered as SOLUTION; pairs tested={t}")
        ok += 1
    print("CONTROL OK", ok)

if __name__ == '__main__':
    if sys.argv[1] == 'control':
        control(); sys.exit()
    PMAX, XDIG = int(sys.argv[2]), int(sys.argv[3])
    LDIG = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    A, B, C = (int(v) for v in sys.argv[5:8]) if len(sys.argv) > 5 else (48, 55, 25)
    res, tested = search(PMAX, XDIG, A, B, C, 10 ** LDIG, log=lambda s: print(s, flush=True))
    n_sol = sum(r[7] == 'SOLUTION' for r in res); n_unr = sum(r[7] == 'UNRESOLVED' for r in res)
    print(f"END PMAX={PMAX} XDIG={XDIG} LDIG={LDIG} A={A} B={B} C={C} (x,y)_tested={tested} candidates={len(res)} solutions={n_sol} unresolved={n_unr}")
