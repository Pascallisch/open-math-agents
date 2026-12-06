# Extend the square-successor list to q = 11, 13, 17, 19 (p <= 15991), with the same partner tests.
import time
from sympy import isprime, primerange, perfect_power, n_order
R = lambda p, m: (p**m - 1)//(p - 1)
P = list(primerange(3, 15992)); t0 = time.time(); tot = 0
for q in (11, 13, 17, 19):
    hits = []
    for p in P:
        if p % q == 1: continue
        a = R(p, q)
        if not isprime(a): continue
        b = R(p**q, q)
        pw = perfect_power(b); base, e = (pw if pw else (b, 1))
        if base % (2*q*q) == 1 and isprime(base): hits.append((p, a, base, e))
    tot += len(hits)
    print('q=%d: %d blocks %s (%.0fs)' % (q, len(hits), [(h[0], len(str(h[2])), h[3]) for h in hits], time.time() - t0))
    for (p, li, lj, e) in hits:
        duals = [(b, n_order(b, li)) for b in P if b != p and b % li not in (0, 1) and b % lj not in (0, 1)
                 and isprime(n_order(b, li)) and n_order(b, li) > 2 and pow(b, n_order(b, li), lj) == 1]
        pure = [(b, m) for b in P if b != p for m in primerange(3, 2000) if b**(m-1) <= lj and R(b, m) == lj]
        print('   p=%d: dual partners %s, pure partners at l_j %s' % (p, duals, pure))
print('total', tot)
