# AE-C2: residues of N1 = 2600351 sigma(T) - 2612925 T modulo 3, 5, 7, 13 forced by (e, f) on actual solutions.
# mod 3, 5, 7: 2612925 = 0, and sigma(T) = 53 / (sigma(317^e) sigma(631^f)) (from sigma(Q) = 53 mod 105, as
#   104 sigma(Q) = 105 Q + 157 and 104 = -1 mod 105).  mod 13: N1 = -2612925 T with T = 12 / (317^e 631^f).
from math import gcd
def sig_pp_mod(p, a, m):
    return sum(pow(p, i, m) for i in range(a + 1)) % m
res = {}
for e in range(2, 2 + 420, 2):            # e even; period of everything below divides 420
    if e % 3 == 2: continue
    for f in range(1, 1 + 420):
        if gcd(f + 1, 105) != 1: continue
        r = {}
        for m in (3, 5, 7):
            s = (sig_pp_mod(317, e, m) * sig_pp_mod(631, f, m)) % m
            assert s != 0
            sT = (53 * pow(s, -1, m)) % m
            r[m] = (2600351 * sT) % m
        T13 = (12 * pow(pow(317, e, 13) * pow(631, f, 13), -1, 13)) % 13
        r[13] = (-2612925 * T13) % 13
        n = next(x for x in range(1365) if all(x % m == r[m] for m in (3, 5, 7, 13)))
        res.setdefault(n, set()).add((e % 420, f % 420))
cls = sorted(res)
print('allowed N1 mod 1365 (3*5*7*13):', len(cls), cls)
print('17 allowed:', 17 in res)
small = [n for n in range(1, 400, 2) if n % 1365 in res]
print('smallest odd allowed N1:', small[:12])
