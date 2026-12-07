"""AE-P1 (Posca, Team Existence, E470-P1): exact search for odd Q with 317 | Q, no other prime <= 942 (631 excluded
in this first scope), and
        104 sigma(Q) = 105 Q + 157            (equivalently sigma(315Q) = 2*315Q + 942).
Family searched here: Q = 317^4 * h_1 * ... * h_{k-2} * p * q with distinct primes 942 < h_1 < ... < h_{k-2} < p < q
(all singletons).  H = 317^4 * h_1 ... h_{k-2} is the prefix (>= 7 bases when k >= 8); p, q are the two largest.

Exact tree (alpha = 104, beta = 105, c = 157 in production; controls use other (alpha, beta, c)):
  A = alpha sigma(H), B = beta H, d = B - A.   Every prefix must be deficient: d > 0 (adding primes raises the index).
  next prime h needs  h > A/d  (so the extended prefix stays deficient: alpha S (h+1) < beta H h)
               and    A (h+1)^r > B h^r   (r primes still to add, all >= h: otherwise the index can never reach beta/alpha)
  completion (r = 2):  alpha S (p+1)(q+1) = beta H p q + c   <=>   (d p - A)(d q - A) = A B - c d =: M.
    M > 0 (AB >> cd here; M == 0 is reported separately).  Both factors must be positive (if both negative,
    their product < A^2 < M), and p < q means f := d p - A <= isqrt(M).  So p in (max(h_max, A/d), (A+isqrt(M))/d].
    route W (window): if that range holds <= WMAX integers, every prime p in it is tested: f | M, q = (M/f + A)/d.
    route F (factor):  otherwise M is factored completely (PARI), and every divisor f <= sqrt(M) with
                        f = -A (mod d) is tested.  If factoring exceeds its time limit the prefix is logged as GAP.
  Every hit is re-verified from the factorization: alpha*sigma(Q) - beta*Q == c, primality of all bases.
Weirdness of a production hit: divisors of N = 315 Q up to 942 are those of 315 and 317; they sum to 941 < 942,
so E = 942 is not a sum of distinct divisors (R372 criterion; asserted again in verify()).

  python3 ae_search.py run k H1LO H1HI OUT      (all prefixes whose first fresh prime h_1 is in [H1LO, H1HI])
  python3 ae_search.py control
"""
import sys, os, time, signal
from math import isqrt
from gmpy2 import mpz, is_prime as gis_prime, next_prime
import cypari2
pari = cypari2.Pari(); pari.allocatemem(400 * 10**6, silent=True) if hasattr(pari, 'allocatemem') else None
WMAX = 2 * 10**6; FACT_SECS = 120
def sig(p, e): return (p**(e + 1) - 1) // (p - 1)
BASE = [(317, 4)]
def isprime(n): return n > 1 and gis_prime(mpz(n), 30)
def nextp(n): return int(next_prime(mpz(n)))

class TO(Exception): pass
def _alarm(signum, frame): raise TO()
def factor_M(M, secs):
    signal.signal(signal.SIGALRM, _alarm); signal.alarm(secs)
    try:
        F = pari.factor(M)
        signal.alarm(0)
        ps = [int(x) for x in F[0]]; es = [int(x) for x in F[1]]
        for p in ps: assert pari.isprime(p) if p > 2**64 else isprime(p)
        return list(zip(ps, es))
    except TO:
        return None
    finally:
        signal.alarm(0)

def complete(H, S, hs, alpha, beta, c, stats, hits, log, base=BASE):
    A, B = alpha * S, beta * H; d = B - A
    M = A * B - c * d
    if M == 0:
        stats['M0'] += 1; log(f"ZERO_RESULTANT H_primes={hs}"); return
    if M < 0: stats['Mneg'] += 1; return
    r = isqrt(M)
    hmax = hs[-1] if hs else base[-1][0]
    plo = max(hmax + 1, A // d + 1)
    phi = (A + r) // d
    if phi < plo: stats['empty'] += 1; return
    used = set(x for x, _ in base) | set(hs)
    def test_f(f):
        if f <= 0 or M % f: return
        p, rp = divmod(f + A, d)
        if rp: return
        g = M // f; q, rq = divmod(g + A, d)
        if rq or not (hmax < p < q): return
        if p in used or q in used or not isprime(p) or not isprime(q): return
        hits.append(tuple(hs) + (p, q)); log(f"HIT H_primes={hs} p={p} q={q}")
    if phi - plo <= WMAX:
        stats['W'] += 1; stats['Wints'] += phi - plo + 1
        p = nextp(plo - 1)
        while p <= phi:
            if p not in used: test_f(d * p - A)
            p = nextp(p)
        return
    F = factor_M(M, FACT_SECS)
    if F is None:
        stats['GAP'] += 1; log(f"GAP factor-timeout H_primes={hs} p_range=[{plo},{phi}] M_digits={len(str(M))}"); return
    stats['F'] += 1
    # enumerate divisors f <= r, f = -A mod d (all divisors, filtered; tau(M) logged)
    divs = [1]
    for pr, e in F:
        divs = [x * pr**i for x in divs for i in range(e + 1) if x * pr**i <= r]
    stats['Fdivs'] += len(divs)
    t = (-A) % d
    for f in divs:
        if f % d == t: test_f(f)

def units(k, alpha=104, beta=105, base=BASE, minprime=943):
    """all valid (h1, h2) pairs of the tree (same bounds as rec), in increasing order."""
    H0 = 1; S0 = 1
    for p, e in base: H0 *= p**e; S0 *= sig(p, e)
    out = []
    def cand(hs, H, S):
        r = k - len(hs); A, B = alpha * S, beta * H; d = B - A
        if d <= 0: return []
        last = hs[-1] if hs else minprime - 1
        h = nextp(max(last, A // d)); res = []
        while A * (h + 1)**r > B * h**r:
            if h not in (3, 5, 7, 317, 631): res.append(h)
            h = nextp(h)
        return res
    for h1 in cand([], H0, S0):
        for h2 in cand([h1], H0 * h1, S0 * (h1 + 1)): out.append((h1, h2))
    return out

def search(k, alpha, beta, c, h1lo, h1hi, stats, hits, log, base=BASE, minprime=943, prefix_done=None, fixed=None):
    H0 = 1; S0 = 1
    for p, e in base: H0 *= p**e; S0 *= sig(p, e)
    if fixed:
        H1, S1 = H0, S0
        for h in fixed: H1 *= h; S1 *= h + 1

    def rec(hs, H, S):
        r = k - len(hs)
        A, B = alpha * S, beta * H; d = B - A
        if d <= 0: return
        if r == 2:
            stats['prefixes'] += 1; complete(H, S, hs, alpha, beta, c, stats, hits, log, base); return
        last = hs[-1] if hs else minprime - 1
        h = nextp(max(last, A // d))          # h > A/d and h > last
        if not hs: h = max(h, nextp(h1lo - 1))
        while A * (h + 1)**r > B * h**r:
            if not hs and h > h1hi: break
            if h not in (3, 5, 7, 317, 631):
                rec(hs + [h], H * h, S * (h + 1))
                if not hs and prefix_done: prefix_done(h)
            h = nextp(h)
    if fixed: rec(list(fixed), H1, S1)
    else: rec([], H0, S0)

def verify(Q_factors, alpha=104, beta=105, c=157):
    Q = 1; S = 1
    for p, e in Q_factors: assert isprime(p); Q *= p**e; S *= sig(p, e)
    lhs, rhs = alpha * S, beta * Q + c
    return Q, S, lhs, rhs, lhs == rhs

def control():
    # planted (alpha, beta, c): choose Q_planted, then alpha*sigma(Q) - beta*Q = 1 with alpha ~ Q (extended Euclid),
    # so beta/alpha ~ sigma(Q)/Q and the tree bounds are those of a genuine near-equation.
    from sympy import mod_inverse
    cases = [[947, 953, 967, 971, 977, 983], [947, 953, 967, 971, 977, 1009, 1013], [1019, 1021, 1031, 1033, 1039, 1049]]
    for hsp in cases:
        k = len(hsp) + 2
        S_H = sig(317, 4); H = 317**4
        for h in hsp: S_H *= h + 1; H *= h
        # pick p, q above hsp
        p = nextp(hsp[-1] * 13); q = nextp(p * 3)
        Q = H * p * q; S = S_H * (p + 1) * (q + 1)
        from math import gcd
        if gcd(S, Q) != 1: continue
        alpha = mod_inverse(S, Q); beta = (alpha * S - 1) // Q
        assert alpha * S - beta * Q == 1
        for wmax in (WMAX, 0):          # route W, then route F (forced)
            globals()['WMAX'] = wmax
            stats = {'prefixes': 0, 'W': 0, 'Wints': 0, 'F': 0, 'Fdivs': 0, 'GAP': 0, 'M0': 0, 'Mneg': 0, 'empty': 0}; hits = []
            search(k, alpha, beta, 1, hsp[0], hsp[0], stats, hits, lambda m: None)
            ok = tuple(hsp) + (p, q) in hits
            print(f"control k={k} planted={hsp}+({p},{q}) WMAX={wmax} found={ok} stats={stats}", flush=True)
            assert ok
        globals()['WMAX'] = 2 * 10**6
    # production small-divisor fact
    small = [x for x in range(1, 943) if (315 * 317) % x == 0]
    assert sum(small) == 941, sum(small)
    print("small divisors of 315*317 up to 942:", small, "sum", sum(small), "< 942")
    print("CONTROL OK")

if __name__ == '__main__':
    if sys.argv[1] == 'control': control(); sys.exit()
    k, h1lo, h1hi, out = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    f = open(out, 'a')
    def log(m): f.write(m + "\n"); f.flush()
    stats = {'prefixes': 0, 'W': 0, 'Wints': 0, 'F': 0, 'Fdivs': 0, 'GAP': 0, 'M0': 0, 'Mneg': 0, 'empty': 0}; hits = []
    t0 = time.time()
    search(k, 104, 105, 157, h1lo, h1hi, stats, hits, log,
           prefix_done=lambda h: log(f"H1_DONE h1={h} t={time.time()-t0:.0f}s stats={stats} hits={len(hits)}"))
    for hp in hits:
        hs = list(hp)
        Q, S, lhs, rhs, ok = verify([(317, 4)] + [(x, 1) for x in hs])
        log(f"VERIFIED_HIT Q=317^4*{'*'.join(map(str, hs))} Q={Q} sigma={S} 104sigma={lhs} 105Q+157={rhs} equal={ok}")
    log(f"DONE k={k} h1 in [{h1lo},{h1hi}] stats={stats} hits={len(hits)} secs={time.time()-t0:.0f}")
