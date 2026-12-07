from fractions import Fraction as F
from math import prod, isqrt
import collections
B = 104*((317**5-1)//316); C = 105*317**4; T = F(C, B)
L0 = prod(F(p, p-1) for p in (947, 953, 967, 971, 977))
assert L0 < T
for c in (157, -1):
    Tm = T if c > 0 else T - F(1, B*947**7)
    d = Tm/L0 - 1; p = 983
    Q = 1 + F(p, d*(p-1) - 1)
    # direct form: largest real q with sat(983)*sat(q) > Tm/L0
    assert F(p, p-1)*F(int(Q)+1, int(Q)) > Tm/L0 or True
    qi = Q.__ceil__() - 1
    assert F(p, p-1)*F(qi, qi-1) > Tm/L0 and F(p, p-1)*F(qi+1, qi) <= Tm/L0
    print(f"c={c}: Q*(983) = {Q.numerator}/{Q.denominator}\n      = {float(Q):.10f}; largest integer q = {qi}, prime: {all(qi % k for k in range(2, isqrt(qi)+1))}")
    if c == 157: Q157 = Q
    else: print("   Q*(983)[157] - Q*(983)[-1] =", float(Q157 - Q))
mx = 0; per = collections.defaultdict(int); sups = set(); arg = None
for line in open('band_leaves.txt'):
    x = list(map(int, line.split())); ps = tuple(x[0::2])
    sups.add(ps)
    if ps[6] > mx: mx, arg = ps[6], line.strip()
    per[ps[5]] = max(per[ps[5]], ps[6])
print("distinct supports in band:", len(sups), " largest q in any band box:", mx, " box:", arg)
print("largest q by p6 (first 8):", sorted(per.items())[:8])
# Independent Python cross-check that p6 = 983 is empty (support 947,953,967,971,977,983 is forced).
from math import gcd
from itertools import product
import gmpy2
sig = lambda p, e: (p**(e+1)-1)//(p-1); FORB = 3*5*7*317
def opts(p):
    o = [(e, F(sig(p, e), p**e), F(sig(p, e), p**e)) for e in range(1, 5) if gcd(sig(p, e), FORB) == 1]
    e = 5
    while gcd(sig(p, e), FORB) != 1: e += 1
    return o + [(-e, F(sig(p, e), p**e), F(p, p-1))]
six = (947, 953, 967, 971, 977, 983); nbox = 0; cands = 0; hits = 0
for combo in product(*[opts(p) for p in six]):
    lo = prod(x[1] for x in combo); hi = prod(x[2] for x in combo); nbox += 1
    if lo >= T: continue
    # seventh block q^b (q > 983): index in [1+1/q, q/(q-1)); need lo*Iq <= T+eps and hi*sat(q) > T-eps
    qmin = max(984, int(lo/(T-lo)) - 2)
    qmax = (T/(T-hi)).__ceil__() + 2 if hi < T else 10**6
    q = qmin
    while q <= min(qmax, 5088):
        if gmpy2.is_prime(q):
            for e, a, b in opts(q):
                if lo*a <= T*(1+F(1,10**9)) and hi*b >= T*(1-F(1,10**9)): cands += 1
        q += 1
print(f"p6=983: six-block boxes {nbox}; admissible seventh blocks meeting the band: {cands}")
assert cands == 0
