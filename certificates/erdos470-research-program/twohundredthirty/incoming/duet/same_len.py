# Two dual blocks of the same prime length m sharing the output pair {l1,l2} (any base size).
# If R_m(p)=l1^a l2^b and R_m(p')=l1^a' l2^b', then p' = p^(k_i) mod l_i^(min exps), so p' lies in one of (m-1)^2
# CRT residue classes modulo l1*l2. Search: p up to PMAX with R_m(p) having exactly two primitive prime factors >313,
# candidates p' = residue + t*l1*l2 (t < TMAX), p' prime, test R_m(p') for {l1,l2}-support.
import sys, time
from sympy import primerange, factorint, isprime
from sympy.ntheory.modular import crt
R = lambda p, m: (p**m - 1)//(p - 1)
def run(m, PMAX, TMAX):
    t0 = time.time(); duals = 0; tests = 0; found = []
    for p in primerange(3, PMAX):
        f = factorint(R(p, m))
        if len(f) != 2: continue
        l1, l2 = sorted(f)
        if l1 <= 313 or l1 % (2*m) != 1 or l2 % (2*m) != 1: continue
        duals += 1
        pk1 = sorted({pow(p, k, l1) for k in range(1, m)}); pk2 = sorted({pow(p, k, l2) for k in range(1, m)})
        M = l1*l2
        for r1 in pk1:
            for r2 in pk2:
                r = int(crt([l1, l2], [r1, r2])[0])
                for t in range(TMAX):
                    q = r + t*M
                    if q == p or q < 3 or not isprime(q): continue
                    tests += 1
                    v = R(q, m)
                    for l in (l1, l2):
                        while v % l == 0: v //= l
                    if v == 1: found.append((m, p, q, f, factorint(R(q, m))))
    print('m=%d p<%d t<%d: dual blocks %d, prime partners tested %d, shared-output pairs %s (%.0fs)' % (m, PMAX, TMAX, duals, tests, found, time.time() - t0), flush=True)
run(3, 10**6, 200)
run(5, 2*10**4, 50)
run(7, 3000, 20)
