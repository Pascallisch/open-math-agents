# Squared outputs in dual blocks: primes 313 < l <= 2*10^7, odd prime m <= 97 with m | l-1, and a prime base p <= 15991
# of exact order m modulo l^2 (so l^2 | Phi_m(p)). Method: a primitive m-th root of unity r mod l^2 and its powers.
import time
from sympy import primerange, isprime
X = 2*10**7; MS = list(primerange(3, 98)); PB = 15991
t0 = time.time(); hits = []; tested = 0
for l in primerange(317, X + 1):
    L2 = l*l; e = l*(l - 1)
    for m in MS:
        if (l - 1) % m: continue
        tested += 1
        h = 2
        while True:
            r = pow(h, e//m, L2)
            if r != 1: break
            h += 1
        x = r
        for j in range(1, m):
            if x <= PB and x > 2 and isprime(x) and x % l != 1: hits.append((l, m, x))
            x = x*r % L2
print('(l,m) pairs tested %d in %.0fs' % (tested, time.time() - t0))
print('prime bases p<=15991 of order m modulo l^2:', hits)
