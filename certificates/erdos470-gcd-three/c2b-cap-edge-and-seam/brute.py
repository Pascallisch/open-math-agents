# Brute-force test of Lemma 9 (full-mass chain) on small odd deficient n.
# n good: P(n) (proper-divisor subset sums) contains [F, s-F], holes below F pairwise >= 3 apart,
# where F = 1 + largest hole below s/2. Test every prime q not dividing n with
#   D + 2F - 1 <= q <= s - 2F + 1,  exponents a = 1, 2,
# and check P(n q^a) has holes exactly L ∪ (s' - L), L = holes of P(n) below F.
import sys
from sympy import divisors, isprime, primerange
def P(n):
    b = 1
    for d in divisors(n)[:-1]:
        b |= b << d
    return b
def holes(bits, s):
    miss = ((1 << (s + 1)) - 1) & ~bits
    b = bin(miss)[2:][::-1]
    return [i for i, c in enumerate(b) if c == '1']
NMAX = int(sys.argv[1]); tested = 0; bad = 0; cores = 0
for n in range(3, NMAX, 2):
    sig = sum(divisors(n)); s = sig - n; D = n - s
    if D <= 0: continue
    bits = P(n); hs = holes(bits, s)
    low = [h for h in hs if h <= s // 2]
    F = (max(low) + 1) if low else 0
    if s - 2 * F + 1 < 1: continue
    if any(b - a < 3 for a, b in zip(hs, hs[1:])): continue
    lo, hi = D + 2 * F - 1, s - 2 * F + 1
    if lo > hi: continue
    cores += 1
    for q in primerange(max(lo, 3), hi + 1):
        if n % q == 0: continue
        for a in (1, 2):
            m = n * q ** a
            if m > 4 * 10 ** 7: break
            s2 = sum(divisors(m)) - m
            h2 = holes(P(m), s2)
            want = sorted(set(low) | {s2 - h for h in low})
            tested += 1
            if h2 != want:
                bad += 1
                if bad <= 10: print("FAIL", n, q, a, F, low, h2[:20])
print("cores", cores, "tests", tested, "failures", bad)
