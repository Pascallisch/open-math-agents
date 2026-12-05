"""Excess-22, one quartic: N = 3 * 5^4 * 11^c * prod q_i^{e_i}, k fresh primes q_1<...<q_k (>22, not 3,5,11),
e_i = 2 except e_j = 4 for exactly one position j (0-based, in increasing order of the primes).

sigma(N) = 2N + 22  <=>  K * prod sigma(q^e) = L * prod q^e + 1,  K = 142*sigma(11^c), L = 1875*11^(c-1).

Exact tree search (same scheme as ../erdos470-excess22-posca/search22.py, generalized to exponent patterns).
With P1 = K*prod(chosen sigma), P2 = L*prod(chosen q^e):
  * lower bound (r >= 2 remaining): P1*sigma(q^e) - P2*q^e < 1   (else P1'X1 - P2'X2 >= X1 > 1);
    the set {x>0 : P1 sigma(x^e) - P2 x^e >= 1} is an interval [0, root] (one sign change), found by bisection.
  * upper bound: P1 * prod_{remaining e'} sigma(q^e') > P2 * prod q^e'   (ratios sigma(q^e)/q^e decrease in q).
  * last prime: P1 sigma(q^e) = P2 q^e + 1 solved exactly as an integer root (unique positive root).
Penultimate primes above CAP are not enumerated; such intervals are reported as UNTESTED and closed by `close`.

  python3 search_quartic.py run c k j [CAP]
  python3 search_quartic.py close c k j q1,..,q_{k-2} LO HI
  python3 search_quartic.py control
  python3 search_quartic.py squares c k [CAP]      (all exponents 2: cross-check against search22.py)
"""
import sys
from sympy import nextprime, isprime, primerange, sieve
sieve.extend(10**5)   # speeds primerange on large windows (segmented sieve up to 10^10)

def sig(q, e): return (q**(e + 1) - 1) // (q - 1)
def KL(c): return 142 * sig(11, c), 1875 * 11**(c - 1)
def ok_prime(q): return q > 22 and q not in (3, 5, 11)

def last_prime(P1, P2, e):
    """integer q > 1 with P1*sigma(q^e) = P2*q^e + 1, or None."""
    if P2 <= P1: return None
    h = lambda x: P2 * x**e + 1 - P1 * sig(x, e)     # negative then positive, one positive root
    a, b = 1, 2
    while h(b) < 0: a, b = b, 2 * b
    while b - a > 1:
        m = (a + b) // 2
        if h(m) < 0: a = m
        else: b = m
    return b if h(b) == 0 else None

def first_ok(P1, P2, e, q):
    """smallest prime >= q with P1 sigma(q^e) - P2 q^e < 1 (q itself prime)."""
    f = lambda x: P1 * sig(x, e) - P2 * x**e
    if f(q) < 1: return q
    if P2 <= P1: return None
    a, b = q, 2 * q
    while f(b) >= 1: b *= 2
    while b - a > 1:
        m = (a + b) // 2
        if f(m) >= 1: a = m
        else: b = m
    q = nextprime(a); assert f(q) < 1
    return q

def search(K, L, exps, cap, out, untested, stats):
    k = len(exps)
    def ub(P1, P2, q, rem):
        A, B = P1, P2
        for e in rem: A *= sig(q, e); B *= q**e
        return A > B
    def rec(chosen, P1, P2):
        i = len(chosen); r = k - i; e = exps[i]
        last = chosen[-1] if chosen else 22
        if r == 1:
            stats['last'] += 1
            q = last_prime(P1, P2, e)
            if q and q > last and ok_prime(q) and isprime(q): out.append(tuple(chosen) + (q,))
            return
        q = first_ok(P1, P2, e, nextprime(last))
        if q is None: return
        rem = exps[i:]
        if r == 2:
            if not ub(P1, P2, q, rem): return
            a, b = q, 2 * q
            while ub(P1, P2, b, rem): a, b = b, 2 * b
            while b - a > 1:
                m = (a + b) // 2
                if ub(P1, P2, m, rem): a = m
                else: b = m
            hi = a
            for p in primerange(q, min(hi, cap) + 1):
                if not ok_prime(p): continue
                stats['pen'] += 1
                rec(chosen + [p], P1 * sig(p, e), P2 * p**e)
            if hi > cap: untested.append((tuple(chosen), max(q, cap + 1), hi))
            return
        while ub(P1, P2, q, rem):
            if ok_prime(q): rec(chosen + [q], P1 * sig(q, e), P2 * q**e)
            q = nextprime(q)
    rec([], K, L)

def exps_of(k, j): return [4 if i == j else 2 for i in range(k)]

def weird_check(c, qs, exps):
    N = 3 * 5**4 * 11**c; S = 4 * 781 * sig(11, c)
    for q, e in zip(qs, exps): N *= q**e; S *= sig(q, e)
    small = [d for d in range(1, 23) if N % d == 0]
    sums = {0}
    for d in small: sums |= {s + d for s in sums}
    return N, S, S - 2 * N, small, (22 in sums)

def report(tag, c, exps, cap, out, unt, st):
    for qs in out:
        N, S, E, small, rep = weird_check(c, qs, exps)
        print("SOLUTION %s qs=%s exps=%s N=%d sigma=%d sigma-2N=%d small=%s 22_rep=%s" % (tag, qs, exps, N, S, E, small, rep), flush=True)
    print("%s cap=%d penultimate_primes_tested=%d last_solves=%d solutions=%d untested_intervals=%d"
          % (tag, cap, st['pen'], st['last'], len(out), len(unt)), flush=True)
    for u in unt: print("UNTESTED prefix=%s penultimate_prime_in=[%d,%d]" % u, flush=True)

def control():
    def eg(a, b):
        if b == 0: return a, 1, 0
        g, x, y = eg(b, a % b); return g, y, x - (a // b) * y
    for qs, exps in [((23,), [4]), ((23, 29), [4, 2]), ((23, 29), [2, 4]), ((23, 29, 31), [4, 2, 2]),
                     ((23, 29, 31), [2, 4, 2]), ((23, 29, 31), [2, 2, 4]), ((23, 29, 31, 37), [2, 2, 2, 4]),
                     ((29, 41, 43, 59, 61), [2, 2, 4, 2, 2]), ((23, 29, 31), [2, 2, 2])]:
        X1 = X2 = 1
        for q, e in zip(qs, exps): X1 *= sig(q, e); X2 *= q**e
        g, x, y = eg(X1, X2); assert g == 1
        K = x % X2; L = (K * X1 - 1) // X2
        assert K * X1 - L * X2 == 1 and K > 0 and L > 0
        out, unt, st = [], [], {'last': 0, 'pen': 0}
        search(K, L, exps, 10**7, out, unt, st)
        assert qs in out, (qs, exps, out, unt)
        print("control qs=%s exps=%s K=%d L=%d found=%s untested=%d OK" % (qs, exps, K, L, out, len(unt)), flush=True)
    print("CONTROL OK", flush=True)

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'control': control(); sys.exit()
    if mode in ('run', 'squares'):
        c, k = int(sys.argv[2]), int(sys.argv[3])
        if mode == 'run': j = int(sys.argv[4]); exps = exps_of(k, j); rest = sys.argv[5:]
        else: j = None; exps = [2] * k; rest = sys.argv[4:]
        cap = int(rest[0]) if rest else 10**7
        K, L = KL(c); out, unt, st = [], [], {'last': 0, 'pen': 0}
        search(K, L, exps, cap, out, unt, st)
        report("c=%d k=%d quartic_index=%s exps=%s K=%d L=%d" % (c, k, j, exps, K, L), c, exps, cap, out, unt, st)
    elif mode == 'close':
        c, k, j = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); exps = exps_of(k, j)
        pre = [int(x) for x in sys.argv[5].split(',')]; lo, hi = int(sys.argv[6]), int(sys.argv[7])
        assert len(pre) == k - 2
        K, L = KL(c); P1, P2 = K, L
        for q, e in zip(pre, exps): P1 *= sig(q, e); P2 *= q**e
        e1, e2 = exps[k - 2], exps[k - 1]; n = sol = 0
        for p in primerange(lo, hi + 1):
            if not ok_prime(p): continue
            n += 1
            q = last_prime(P1 * sig(p, e1), P2 * p**e1, e2)
            if q and q > p and isprime(q):
                sol += 1; print("SOLUTION", pre + [p, q], exps, weird_check(c, pre + [p, q], exps)[2:], flush=True)
        print(f"close c={c} k={k} quartic_index={j} prefix={pre} penultimate in [{lo},{hi}] primes_tested={n} solutions={sol}", flush=True)
