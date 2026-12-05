# Dead residues for M/2 < q < H: every c in (M-q, q) has no digit option j (c+jq never in Y=Sigma(H)),
# so P(H q^k) misses every x = c mod q, x <= S_k, at every height k. Check the superset claim and,
# for k=1, that the predicted periodic holes are genuinely missing from the full bitset of P(Hq).
import sys
from sympy import divisors, primerange
def Pbits(n):
    b = 1
    for d in divisors(n)[:-1]: b |= b << d
    return b
NMAX = int(sys.argv[1]); tests = bad = 0; extra = 0
for H in range(9, NMAX, 2):
    ds = divisors(H); M = sum(ds); s = M - H
    if H - s <= 0 or s < 20: continue
    b = Pbits(H); Y = b | (b << H)
    for q in primerange(M // 2 + 1, H):
        if H % q == 0 or 2 * q <= M: continue
        ys = bin(Y)[2:][::-1]
        empty = [c for c in range(q) if not any(c + j * q < len(ys) and ys[c + j * q] == '1' for j in range(4))]
        pred = list(range(M - q + 1, q))
        tests += 1
        if not set(pred) <= set(empty): bad += 1; print("FAIL", H, q)
        extra += len(set(empty) - set(pred))
        if H * q < 2 * 10 ** 6:
            m = H * q; sm = sum(divisors(m)) - m; bs = bin(Pbits(m))[2:][::-1]
            ps = set(pred); miss = [x for v in range(sm // q + 1) for x in [q * v + c for c in pred] if x <= sm and x < len(bs) and bs[x] == '1']
            if miss: bad += 1; print("BITSET FAIL", H, q, miss[:5])
print("H <", NMAX, "primes with M/2<q<H tested", tests, "failures", bad, "extra empty residues beyond (M-q,q)", extra)
