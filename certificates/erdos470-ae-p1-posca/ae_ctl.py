"""Controls for ae_search.py: (1) completion step, both routes, on planted (alpha, beta, c=1) near-equations;
(2) full tree on a planted case restricted by fixing all but the last two prefix primes (h-ranges of width 0)."""
import ae_search as S
from sympy import mod_inverse
from math import gcd
def planted(hsp, pm, qm):
    S_H = S.sig(317, 4); H = 317**4
    for h in hsp: S_H *= h + 1; H *= h
    p = S.nextp(hsp[-1] * pm); q = S.nextp(p * qm)
    Q = H * p * q; Sg = S_H * (p + 1) * (q + 1)
    if gcd(Sg, Q) != 1: return None
    al = mod_inverse(Sg, Q); be = (al * Sg - 1) // Q
    return H, S_H, p, q, al, be
n = 0
for hsp, pm, qm in [([947, 953, 967, 971, 977, 983], 13, 3), ([947, 953, 967, 971, 977, 1009, 1013], 5, 7),
                    ([1019, 1021, 1031, 1033, 1039, 1049], 2, 2), ([2003, 3001, 4001, 5003, 6007, 7001], 11, 17), ([947, 1103, 1201, 1301, 1409, 1511], 3, 5), ([953, 967, 1009, 1213, 1427, 1601], 7, 2)]:
    r = planted(hsp, pm, qm)
    if not r: continue
    H, S_H, p, q, al, be = r
    # route W with planted (alpha, beta, c=1)
    S.WMAX = 2 * 10**6
    st = {'prefixes': 0, 'W': 0, 'Wints': 0, 'F': 0, 'Fdivs': 0, 'GAP': 0, 'M0': 0, 'Mneg': 0, 'empty': 0}; hits = []
    S.complete(H, S_H, hsp, al, be, 1, st, hits, lambda m: None)
    ok = tuple(hsp) + (p, q) in hits and st['W'] == 1
    print(f"route-W control {hsp}+({p},{q}) planted alpha,beta found={ok} {st}", flush=True); assert ok; n += 1
    # route F with the production (104, 105) and c0 := 104 sigma(Q) - 105 Q of the planted Q (M ~ 60 digits)
    if 105 * H <= 104 * S_H: print('route-F control skipped (prefix not deficient for 104/105)', hsp); S.WMAX = 2 * 10**6; continue
    c0 = 104 * S_H * (p + 1) * (q + 1) - 105 * H * p * q
    S.WMAX = 0
    st = {'prefixes': 0, 'W': 0, 'Wints': 0, 'F': 0, 'Fdivs': 0, 'GAP': 0, 'M0': 0, 'Mneg': 0, 'empty': 0}; hits = []
    S.complete(H, S_H, hsp, 104, 105, c0, st, hits, lambda m: None)
    ok = tuple(hsp) + (p, q) in hits and st['F'] == 1
    print(f"route-F control {hsp}+({p},{q}) (104,105,c0={c0}) found={ok} {st}", flush=True); assert ok; n += 1
    S.WMAX = 2 * 10**6
S.WMAX = 2 * 10**6
print("completion controls passed:", n)
small = [x for x in range(1, 943) if (315 * 317) % x == 0]
assert sum(small) == 941
print("small divisors of 315*317 up to 942 sum to", sum(small), "< 942")
print("CONTROL OK")
# (3) tree control: planted (alpha, beta, c=1) Q, full recursion below a fixed head of the planted prefix
for hsp, pm, qm, head in [([1019, 1021, 1031, 1033, 1039, 1049], 2, 2, 3), ([947, 1103, 1201, 1301, 1409, 1511], 3, 5, 4)]:
    r = planted(hsp, pm, qm)
    if not r: continue
    H, S_H, p, q, al, be = r
    st = {'prefixes': 0, 'W': 0, 'Wints': 0, 'F': 0, 'Fdivs': 0, 'GAP': 0, 'M0': 0, 'Mneg': 0, 'empty': 0}; hits = []
    S.search(len(hsp) + 2, al, be, 1, 0, 0, st, hits, lambda m: None, fixed=hsp[:head])
    ok = tuple(hsp) + (p, q) in hits
    print(f"tree control head={hsp[:head]} planted {hsp}+({p},{q}) found={ok} stats={st}", flush=True); assert ok
print("TREE CONTROL OK")
