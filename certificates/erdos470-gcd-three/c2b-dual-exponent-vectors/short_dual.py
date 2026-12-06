# Short dual blocks: R_m(p), p<=15991 prime, m in {3,5,7}, with exactly two distinct prime factors, both >313,
# both = 1 mod 2m (primitive, unramified). Group by output pair; report any pair carried by two or more blocks.
import time
from sympy import primerange, factorint
R = lambda p, m: (p**m - 1)//(p - 1)
P = list(primerange(3, 15992)); t0 = time.time(); duals = {}; cnt = {}
for m in (3, 5, 7):
    c = 0
    for p in P:
        f = factorint(R(p, m))
        if len(f) == 2 and all(l > 313 and l % (2*m) == 1 for l in f):
            l1, l2 = sorted(f); duals.setdefault((l1, l2), []).append((p, m, f[l1], f[l2])); c += 1
    cnt[m] = c
    print('m=%d: dual blocks %d (%.0fs)' % (m, c, time.time() - t0), flush=True)
shared = {k: v for k, v in duals.items() if len(v) > 1}
print('output pairs carried by two or more short dual blocks:', shared)
sq = [(k, v) for k, v in duals.items() for t in v if max(t[2], t[3]) > 1]
print('short dual blocks with a squared output:', sq)
