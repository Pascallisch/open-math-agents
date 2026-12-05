"""P2-A (Posca, Team Existence): N = y * p^a * q^b, y an odd deficient square coprime to p q, exactly two exterior
primes P0 < p < q, target excess E (sigma(N) - 2N = E), ALL exponents a, b >= 1 at once.

Let s = sigma(y), D = 2y - s > 0, X = p^a, Y = q^b.  Multiplying sigma(N) - 2N = E by (p-1)(q-1):
    s (pX - 1)(qY - 1) - 2y (p-1)(q-1) X Y = E (p-1)(q-1)
    <=>  C X Y - s p X - s q Y = R,   C = s p q - 2y (p-1)(q-1) = 2y(p+q-1) - D p q,   R = E(p-1)(q-1) - s
    <=>  (C X - s q)(C Y - s p) = M,  M = C R + s^2 p q          (when C != 0)
If C <= 0:  C X Y - s(pX + qY) <= -s(p^2 + q^2) < -s < R  (E(p-1)(q-1) > 0)  -> no solution.
If C > 0 and M != 0:  |C X - s q| <= |M|, so X <= (|M| + s q)/C; each X = p^a in range gives at most one Y,
checked to be a power q^b (b >= 1).  M == 0 is reported separately (never occurred).
Pairs: primes P0 < p < q with C(p, q) > 0 (q < 2y(p-1)/(Dp - 2y) when Dp > 2y; else unbounded -> reported).
Every solution is re-verified by computing sigma(N) - 2N directly from the factorization.

  python3 p2a_pairs.py run Y_INT E1,E2 P0 PLO PHI      (p in (max(P0,PLO-1), PHI])
  python3 p2a_pairs.py control
"""
import sys
from sympy import factorint, primerange, nextprime, divisor_sigma
def sig(p, a): return (p**(a + 1) - 1) // (p - 1)
def sigma_y(y): return int(divisor_sigma(y))
def solve_pair(y, s, D, p, q, E):
    C = 2 * y * (p + q - 1) - D * p * q
    if C <= 0: return 'Cneg', []
    R = E * (p - 1) * (q - 1) - s
    M = C * R + s * s * p * q
    if M == 0: return 'M0', [(p, q)]
    bound = (abs(M) + s * q) // C
    out = []; X = p; a = 1
    while X <= bound:
        F1 = C * X - s * q
        if F1 != 0 and M % F1 == 0:
            F2 = M // F1; t = F2 + s * p
            if t > 0 and t % C == 0:
                Y = t // C; b = 0; Z = Y
                while Z % q == 0: Z //= q; b += 1
                if Z == 1 and b >= 1: out.append((a, b))
        X *= p; a += 1
    return 'ok', out
def verify(y, p, a, q, b):
    N = y * p**a * q**b; S = sigma_y(y) * sig(p, a) * sig(q, b); return N, S, S - 2 * N
def run(y, Es, P0, plo, phi, log=print):
    s = sigma_y(y); D = 2 * y - s; assert D > 0
    yf = factorint(y)
    stats = {'pairs': 0, 'Cneg_break': 0, 'M0': 0, 'unbounded_p': 0}; sols = []
    for p in primerange(max(P0 + 1, plo), phi + 1):
        if p in yf: continue
        if D * p <= 2 * y: stats['unbounded_p'] += 1; log(f"UNBOUNDED p={p} (D p <= 2y: C>0 for all q)"); continue
        qmax = (2 * y * (p - 1)) // (D * p - 2 * y) + 1
        if qmax <= p: continue
        for q in primerange(p + 1, qmax + 1):
            if q in yf: continue
            stats['pairs'] += 1
            for E in Es:
                st, out = solve_pair(y, s, D, p, q, E)
                if st == 'Cneg': stats['Cneg_break'] += 1; break
                if st == 'M0': stats['M0'] += 1; log(f"M0 p={p} q={q} E={E}")
                for a, b in out:
                    N, S, Ex = verify(y, p, a, q, b); sols.append((p, a, q, b, E, Ex))
                    log(f"SOLUTION y={y} p={p}^{a} q={q}^{b} E_target={E} sigma(N)-2N={Ex} N={N} sigma={S}")
    log(f"DONE y={y} E={Es} P0={P0} p in [{max(P0+1,plo)},{phi}] stats={stats} solutions={len(sols)}")
    return stats, sols
def control():
    # planted: take the index witness y and a pair (p,q,a,b); target E0 := actual excess; solver must recover it.
    y = 6864928560158761802717678770130889
    s = sigma_y(y); D = 2 * y - s
    for (p, a, q, b) in [(524309, 1, 600011, 1), (524309, 2, 524341, 1), (530000 + 1, 1, 560017, 3)]:
        from sympy import isprime
        p = nextprime(p - 1); q = nextprime(q - 1)
        N, S, E0 = verify(y, p, a, q, b)
        st, out = solve_pair(y, s, D, p, q, E0)
        print("control", p, a, q, b, "E0=", E0, "status", st, "found", out)
        assert (a, b) in out, "planted solution not recovered"
    # algebra identity on random data
    import random
    for _ in range(200):
        p, q = nextprime(random.randint(10**5, 10**6)), nextprime(random.randint(10**6, 2 * 10**6))
        a, b = random.randint(1, 4), random.randint(1, 4); X, Y = p**a, q**b; E = random.choice([6, 18])
        C = s * p * q - 2 * y * (p - 1) * (q - 1); R = E * (p - 1) * (q - 1) - s; M = C * R + s * s * p * q
        lhs = (C * X - s * q) * (C * Y - s * p) - M
        N, S, Ex = verify(y, p, a, q, b)
        assert lhs == C * (p - 1) * (q - 1) * (Ex - E), "identity"
    print("identity (CX-sq)(CY-sp)-M == C(p-1)(q-1)(sigma(N)-2N-E): 200 random checks OK")
    print("CONTROL OK")
if __name__ == '__main__':
    if sys.argv[1] == 'control': control(); sys.exit()
    y = int(sys.argv[2]); Es = [int(e) for e in sys.argv[3].split(',')]
    P0, plo, phi = int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    run(y, Es, P0, plo, phi, log=lambda m: print(m, flush=True))
