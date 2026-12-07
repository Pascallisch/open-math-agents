"""Exact all-height certification of every band box from census7 (631-free, 7 fresh blocks, both shifts)."""
from fractions import Fraction as F
from math import gcd, prod
import sys, time
B = 104*((317**5-1)//316); C = 105*317**4; CS = (157, -1)
if len(sys.argv) > 3: B, C, CS = int(sys.argv[2]), int(sys.argv[3]), (0,)
T = F(C, B)
FORB = 3*5*7*317
sig = lambda p, e: (p**(e+1)-1)//(p-1)
def nextperm(p, e):
    e += 1
    while gcd(sig(p, e), FORB) != 1: e += 1
    return e
stats = dict(boxes=0, finite=0, fin_cert=0, tail=0, below=0, above=0, splits=0, maxdepth=0, resistant=0, mindev_fin=None)
resist = []
def classify(sup, depth=0):
    # sup: list of (p, e, tail)
    stats['maxdepth'] = max(stats['maxdepth'], depth)
    if depth > 400: resist.append(sup); stats['resistant'] += 1; return
    M = prod(p**e for p, e, t in sup); S = prod(sig(p, e) for p, e, t in sup)
    lo = F(S, M)
    if not any(t for _, _, t in sup):
        stats['finite'] += 1
        d = B*S - C*M
        if d in CS: resist.append(('WITNESS', sup, d)); stats['resistant'] += 1; return
        stats['fin_cert'] += 1
        ad = abs(d)
        if stats['mindev_fin'] is None or ad < stats['mindev_fin'][0]: stats['mindev_fin'] = (ad, sup)
        return
    hi = lo
    for p, e, t in sup:
        if t: hi *= F(p, p-1) / F(sig(p, e), p**e)
    if hi <= T - F(1, B*M): stats['below'] += 1; return
    if lo > T + F(157, B*M): stats['above'] += 1; return
    # split the tail prime with the largest remaining gap
    stats['splits'] += 1
    j = max((i for i, (p, e, t) in enumerate(sup) if t), key=lambda i: F(sup[i][0], sup[i][0]-1) - F(sig(sup[i][0], sup[i][1]), sup[i][0]**sup[i][1]))
    p, e, t = sup[j]
    a = list(sup); a[j] = (p, e, False); classify(a, depth+1)
    b = list(sup); b[j] = (p, nextperm(p, e), True); classify(b, depth+1)
t0 = time.time()
for n, line in enumerate(open(sys.argv[1])):
    x = list(map(int, line.split()))
    sup = [(x[2*i], abs(x[2*i+1]), x[2*i+1] < 0) for i in range(7)]
    stats['boxes'] += 1
    if any(s[2] for s in sup): stats['tail'] += 1
    classify(sup)
print({k: (v if k != 'mindev_fin' else (v[0], v[1]) if v else None) for k, v in stats.items()}, "secs", round(time.time()-t0, 1))
print("resistant:", resist[:5])
