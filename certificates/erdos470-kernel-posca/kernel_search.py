"""Exhaustive squarefree search for A*sigma(Q) = B*Q + C with Q = q1*...*qk, primes q1<...<qk > PMIN.

Seed K = 315 = 3^2*5*7: sigma(K) = 624, E = 630, gcd(624, 630) = 6, and
sigma(315 Q) = 2*315*Q + 630  <=>  104 sigma(Q) = 105 (Q + 1)   (A, B, C) = (104, 105, 105).
All primes of Q > 630 = E, so every divisor of N = 315Q up to E divides 315; they sum to 624 < 630,
hence an exact solution N is odd weird.

Tree: prefixes m (primes increasing) with A*sigma(m) < B*m (else index already >= B/A,
and with more primes Q+... the equation would need A sigma(Q) - B Q = C with all later
factors only increasing it; see NOTE), r primes left; next prime p must satisfy the
window test  A*sigma(m)*prod_{r smallest admissible >= p}(x+1) > B*m*prod(x).
With two primes left (p < q), s = A sigma(m), d = B m - s > 0:
    (d p - s)(d q - s) = s^2 + d (s - C)   =>   s/d < p <= (s + isqrt(s^2 + d(s-C)))/d,
and q is forced:  (d' q) = s' - C  with s' = s (p+1), d' = d p - s.
k = 1, 2 are handled directly.

  python3 kernel_search.py k [A B C PMIN]          (defaults: 104 105 105 630)
  python3 kernel_search.py control
"""
import sys
from math import isqrt, prod
from sympy import nextprime, isprime, primerange

def search(k, A, B, C, PMIN, log=None, start=()):
    sols, stats = [], {'prefixes': 0, 'pen': 0}
    def final_one(ps, m, S):
        s = A * S; d = B * m - s
        if d <= 0 or (s - C) % d: return
        q = (s - C) // d
        if q > (ps[-1] if ps else PMIN) and isprime(q):
            sols.append(tuple(ps) + (q,))
    def rec(ps, m, S, r):
        last = ps[-1] if ps else PMIN
        if r == 1:
            final_one(ps, m, S); return
        s = A * S; d = B * m - s
        if r == 2:
            stats['prefixes'] += 1
            if d <= 0: return
            M = s * s + d * (s - C)
            if M <= 0: return
            hi = (s + isqrt(M)) // d
            lo = max(last, s // d)
            for p in primerange(lo + 1, hi + 1):
                stats['pen'] += 1
                final_one(ps + [p], m * p, S * (p + 1))
            return
        p = nextprime(last)
        while True:
            w = [p]
            for _ in range(r - 1): w.append(nextprime(w[-1]))
            if A * S * prod(x + 1 for x in w) <= B * m * prod(w):
                break
            if A * S * (p + 1) < B * m * p:            # prefix stays below B/A
                rec(ps + [p], m * p, S * (p + 1), r - 1)
            p = nextprime(p)
    st = list(start)
    rec(st, prod(st), prod(p + 1 for p in st), k - len(st))
    return sols, stats

def control():
    A, B, PMIN = 104, 105, 630
    # Planted Q: every proper prefix below index B/A and C = A sigma(Q) - B Q in (0, B*q1),
    # the same regime as the real equation (C = 105), so the prefix pruning applies.
    plants = []
    # Bases: every prefix strictly below 105/104 and s/d > last prime, so a closing q exists.
    bases = [(631, 641, 643, 647, 653, 659),
             (631, 641, 643, 647, 653, 1117, 1123),
             (631, 641, 643, 647, 907, 911, 919)]
    for base in bases:
        m = prod(base); S = prod(p + 1 for p in base)
        assert all(A * prod(p + 1 for p in base[:i]) < B * prod(base[:i]) for i in range(1, len(base) + 1))
        s = A * S; d = B * m - s
        q = s // d                     # largest prime q < s/d gives the smallest C > 0
        while not (isprime(q) and s > d * q): q -= 1
        assert q > base[-1]
        plants.append(tuple(base) + (q,))
    for planted in plants:
        Q = prod(planted); S = prod(p + 1 for p in planted)
        C = A * S - B * Q
        assert C > 0
        sols, st = search(len(planted), A, B, C, PMIN)
        print(f"control planted={planted} C={C} recovered={planted in sols} n_solutions={len(sols)} stats={st}")
        assert planted in sols
    print("CONTROL OK")

if __name__ == '__main__':
    if sys.argv[1] == 'control':
        control(); sys.exit()
    k = int(sys.argv[1])
    A, B, C, PMIN = (int(x) for x in sys.argv[2:6]) if len(sys.argv) > 2 else (104, 105, 105, 630)
    sols, st = search(k, A, B, C, PMIN)
    for s in sols:
        print("SOLUTION", s)
    print(f"k={k} A={A} B={B} C={C} PMIN={PMIN} two-left_prefixes={st['prefixes']} penultimate_primes={st['pen']} solutions={len(sols)}")
