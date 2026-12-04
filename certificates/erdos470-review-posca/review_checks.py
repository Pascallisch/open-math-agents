"""Posca's independent review of the exponent-strip step in posca-comparable-powers (research/erdos470 1dcab04990f4).
Written from the README statement only (not from terminal.py): own period computation, own sigma-divisibility
lemma, brute-force t search; plus a sharpening using v5(t sigma(y)) = 1.
"""
from math import gcd, isqrt, prod
from fractions import Fraction as F
import json, random
from sympy import primerange, isprime, factorint, divisor_sigma

ALLOWED = [67, 73, 107, 137] + list(primerange(151, 1001))

def sig_mod(q, b, m):                      # sigma(q^b) mod m, exactly
    return (pow(q, b + 1, m * (q - 1)) - 1) // (q - 1) % m

def forced_d(v48):
    """Power of 2 and 3 forced into sigma(V) for odd V coprime to 3 with V == v48 (mod 48). Own derivation:
    V nonsquare (V !== 1 mod 8 or V == 2 mod 3) => 2 | sigma; V == 3 mod 4 => 4 |; V == 7 mod 8 => 8 |; V == 2 mod 3 => 3 |."""
    v8, v3 = v48 % 8, v48 % 3
    e2 = 0
    if v8 != 1 or v3 == 2: e2 = 1
    if v8 % 4 == 3: e2 = 2
    if v8 == 7: e2 = 3
    return 2 ** e2 * (3 if v3 == 2 else 1)

def period(q):
    # smallest P with q^P == 1 (mod 1152) and sigma(q^(P-1)) == 0 (mod 1375)  <=> state (q^b mod 1152, sigma mod 1375) returns
    P = 1
    while not (pow(q, P, 1152) == 1 and sig_mod(q, P, 1375) == 1): P += 1
    return P

def tmin(q, use_v5):
    P = period(q); best = None; per_b = []
    for b in range(1, P + 1):
        y = pow(q, b, 1152); s55 = sig_mod(q, b, 55); s25 = sig_mod(q, b, 25)
        v = 17 * pow(y, -1, 48) % 48
        mod = 48 * forced_d(v)
        found = None
        # t is fixed mod `mod` by the first test; gcd(mod, 1375) = 1, so 1375 consecutive members cover all residues mod 1375
        t0 = 25 * (q - 1) * pow(y, -1, mod) % mod or mod
        assert (t0 * y - 25 * (q - 1)) % mod == 0 and all((t * y - 25 * (q - 1)) % mod for t in range(1, t0))
        for t in range(t0, t0 + 1375 * mod, mod):
            if (t * s55 - 25 * q) % 55: continue
            if use_v5:
                vt = 0 if t % 5 else (1 if t % 25 else 2)
                vs = 0 if s25 % 5 else (1 if s25 % 25 else 2)
                if vt + vs != 1: continue
            found = t; break
        per_b.append(found)
        if found is not None and (best is None or found < best): best = found
    return P, best, per_b

def lemma_bruteforce(N):
    # sigma divisibility lemma on all odd n coprime to 6 up to N (sieve) + random large structured n
    S = [0] * (N + 1)
    for d in range(1, N + 1):
        for m in range(d, N + 1, d): S[m] += d
    bad = 0
    for n in range(1, N + 1, 2):
        if n % 3 == 0: continue
        if S[n] % forced_d(n % 48): bad += 1
    rnd = random.Random(470); bad2 = 0
    pr = [p for p in primerange(5, 2000)]
    for _ in range(20000):
        n = prod(rnd.choice(pr) ** rnd.randint(1, 5) for _ in range(rnd.randint(1, 6)))
        if int(divisor_sigma(n)) % forced_d(n % 48): bad2 += 1
    return bad, bad2

if __name__ == '__main__':
    bad, bad2 = lemma_bruteforce(300000)
    print(f"sigma lemma: failures among odd n<=300000 coprime to 6: {bad}; among 20000 random structured n: {bad2}")
    pub = {r['q']: r for r in json.load(open('wheel.json'))}
    worst = worst5 = F(0); diffs = []; rows = []
    for q in ALLOWED:
        P, t0, _ = tmin(q, False)
        P5, t5, _ = tmin(q, True)
        r = pub[q]
        # published period is of (q^b mod 1152, sigma mod 55); ours includes sigma mod 1375 -> multiple of it
        assert P % r['period'] == 0
        if t0 != r.get('smallest_t'): diffs.append((q, t0, r.get('smallest_t')))
        c0 = F(55 * q, t0 * q - 25); c5 = F(55 * q, t5 * q - 25)
        worst = max(worst, c0); worst5 = max(worst5, c5)
        rows.append((q, P, t0, t5))
    print("bases", len(ALLOWED), "t_min disagreements with wheel.json:", diffs)
    print("worst constant (README conditions):", worst, float(worst))
    print("worst constant (+ v5(t)+v5(sigma y)=1):", worst5, float(worst5))
    print("small bases (q, period, t_min, t_min with v5):", rows[:4])
    top = sorted(rows, key=lambda r: -F(55 * r[0], r[3] * r[0] - 25))[:5]
    print("largest constants after v5 sharpening:", [(q, t5, str(F(55 * q, t5 * q - 25))) for q, P, t0, t5 in top])
    # rank: b >= 2 for the larger power, a >= 2 too: hmin/lam > max base for every pair in each row
    for PMAX, LDIG in [(400, 0), (400, 20), (1000, 20)]:
        P = [p for p in ALLOWED if p <= PMAX]; worst_ratio = None
        for i, p in enumerate(P):
            for q in P[i + 1:]:
                rest = [r for r in ALLOWED if r not in (p, q)][:20]
                ok = prod(rest) > 10 ** LDIG * q * q    # x >= hmin/lam > q^2 > p^2 => exponents >= 3 even
                assert ok, (p, q)
        print(f"row PMAX={PMAX} lam=10^{LDIG}: hmin/lam > q^2 for every pair (so a, b >= 3)")
