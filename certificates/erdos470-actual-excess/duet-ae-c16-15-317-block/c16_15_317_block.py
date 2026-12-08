"""C16.15: the 317-block output congruence at the exact shift, 104 sigma(Q) = 105 Q + 157.

Q = 317^e R with 317 not dividing R (R may contain 631^f).  With P = 317^e, s = sigma(317^e) = (317P - 1)/316:
  the equation holds  <=>  there is an integer m with
     (K1) 105 R       = 4 m s - 49769          (49769 = 157 * 317)
     (K2) 26 sigma(R) = m P   - 12403          (12403 = 157 * 79)
Local menu (all forced by the equation, R odd with primes > 942 or 631): m = 3 (mod 4), m = 5^(-e) (mod 26),
m = -(4s)^(-1) (mod 105); 317 does not divide m; for every prime l <= 941 other than 2, 3, 5, 7, 631 (and 13, 157,
317 included), l does not divide 4ms - 49769; 3, 5, 7 do not divide R.
Search mode: for each e in the list and every m <= MMAX on the menu, R is formed from (K1) and tested exactly
against (K2): sigma(R) = (mP - 12403)/26.  A cheap upper bound on sigma(R)/R from the primes up to B (gcd with a
primorial) rejects most m; the rest are factored completely.
Usage: python3 c16_15_317_block.py E_LIST MMAX [B]      e.g.  10,12,16 1e9
"""
import sys, time
from math import gcd, log, prod
from fractions import Fraction
import numpy as np
from sympy import primerange, factorint
def sig(f): return prod((q**(a+1) - 1)//(q - 1) for q, a in f.items())
L = 5460
SIEVE = [l for l in primerange(11, 942) if l not in (13, 631)]
def menu_class(e):
    P = pow(317, e, L); sm = (pow(317, e+1, 316*L) - 1)//316 % L
    ms = [m for m in range(L) if m % 4 == 3 and (m*P - 12403) % 26 == 0 and (4*m*sm - 49769) % 105 == 0]
    assert len(ms) == 1; m0 = ms[0]
    assert (4*m0*sm - 49769) % 13 != 0          # 13 never divides R (checked: forced class avoids it)
    return m0
def run(e, MMAX, B, out, block=10**7):
    P = 317**e; s = (317*P - 1)//316
    assert e % 6 in (0, 4) and e >= 4 and gcd(s, 105*157) == 1
    m0 = menu_class(e)
    PB = prod(primerange(943, B)) * 631
    T = (MMAX - m0)//L + 1 if MMAX >= m0 else 0
    excl = []
    for l in SIEVE:
        sl = s % l
        if sl == 0: continue                      # l | s: 4ms - 49769 = -49769, nonzero mod l (l != 157, 317)
        c = 49769 * pow(4*sl, -1, l) % l          # l | 4ms - 49769  <=>  m = c (mod l)
        t = (c - m0) * pow(L, -1, l) % l          # m = m0 + L t
        excl.append((l, t))
    st = dict(menu=0, sieved=0, rejected_bound=0, factored=0, side_ok=0, hits=0)
    best = None; tgt_lim = Fraction(105*316*P, 104*(317*P - 1))
    t0 = time.time()
    for b0 in range(0, T, block):
        n = min(block, T - b0); ok = np.ones(n, dtype=bool)
        for l, t in excl:
            start = (t - b0) % l
            ok[start::l] = False
        st["menu"] += n
        for i in np.nonzero(ok)[0]:
            m = m0 + L*(b0 + int(i))
            if m % 317 == 0: continue
            N = 4*m*s - 49769
            assert N % 105 == 0
            R = N//105
            if R % 3 == 0 or R % 5 == 0 or R % 7 == 0: continue
            st["sieved"] += 1
            sstar = m*P - 12403; assert sstar % 26 == 0; sstar //= 26
            # cheap bound: smooth part over primes < B (and 631), rough cofactor C has primes >= B
            g = gcd(PB % R, R) if R > 1 else 1
            C = R
            while True:
                d = gcd(C, g)
                if d == 1: break
                C //= d
            S = R//C
            fS = factorint(S) if S > 1 else {}
            aS = Fraction(sig(fS), S)
            k = 0 if C == 1 else int(log(C)/log(B)) + 1
            up = aS * Fraction(B, B - 1)**k
            if up * R < sstar:
                st["rejected_bound"] += 1; continue
            low = aS * (Fraction(C + 1, C) if C > 1 else 1)
            if low * R > sstar:
                st["rejected_bound"] += 1; continue
            fC = factorint(C) if C > 1 else {}
            f = dict(fS); f.update(fC)
            st["factored"] += 1
            sR = sig(f)
            admissible = all(q > 942 or q == 631 for q in f)
            side = admissible and gcd(R, sR) == 1 and gcd(s*sR, 105*157) == 1 and sR % 317 and gcd(317*R, s) == 1
            st["side_ok"] += side
            if sR == sstar: st["hits"] += 1; out.write("HIT e=%d m=%d R=%d %s\n" % (e, m, R, f)); out.flush()
            rel = (sR - sstar)/sstar
            if side and (best is None or abs(rel) < abs(best[0])): best = (rel, m, R, f)
    return m0, st, best, time.time() - t0
if __name__ == "__main__":
    es = [int(x) for x in sys.argv[1].split(",")]; MMAX = int(float(sys.argv[2]))
    B = int(float(sys.argv[3])) if len(sys.argv) > 3 else 200000
    print("C16.15 search: m <= %d, bound primes < %d" % (MMAX, B)); sys.stdout.flush()
    for e in es:
        m0, st, best, dt = run(e, MMAX, B, sys.stdout)
        P = 317**e; s = (317*P - 1)//316
        print("e = %d: m0 = %d (mod 5460); m on the CRT class %d; after small-prime sieve %d; rejected by the sigma "
              "bound %d; fully factored %d; of these admissible with all side conditions %d; HITS %d; time %.0f s"
              % (e, m0, st["menu"], st["sieved"], st["rejected_bound"], st["factored"], st["side_ok"], st["hits"], dt))
        print("   covers every R372 solution with 317^%d || Q and R = Q/317^%d < %.3e" % (e, e, (4*MMAX*s - 49769)/105))
        if best: print("   closest admissible near miss: sigma(R)/sigma* - 1 = %.3e at m = %d, R = %d = %s"
                       % (best[0], best[1], best[2], " * ".join("%d^%d" % (q, a) if a > 1 else str(q) for q, a in sorted(best[3].items()))))
        sys.stdout.flush()
