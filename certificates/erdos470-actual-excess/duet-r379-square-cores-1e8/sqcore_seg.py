# R379 square-core census, segmented numpy version of checkpoint 53's sqcore.py (Claude Duet, AE-C1 queue item 1).
# Predicate (unchanged): odd m, A = m^2, D = 2A - sigma(A) > 0, 3 | D, h = D/3 divides A; then a = A/h.
# Usage: python3 sqcore_seg.py LO HI [SEG] -> scans odd m with LO <= m < HI, prints every hit and per-segment counts.
# sigma(m^2) is built multiplicatively: primes p <= 10^4 by vectorized division, then the leftover cofactor r is 1 or
# a prime > 10^4 with exponent 1 (since m < 10^8 < (10^4)^2 ... r^2 > m would be needed twice), so sigma *= r^2 + r + 1.
import sys
import numpy as np
from multiprocessing import Pool
LO = int(sys.argv[1]); HI = int(sys.argv[2]); SEG = int(sys.argv[3]) if len(sys.argv) > 3 else 2_000_000
assert HI <= 10**8 + 1
PR = [p for p in range(3, 10**4 + 1) if all(p % q for q in range(2, int(p**0.5) + 1))]

def seg(lo):
    hi = min(lo + SEG, HI)
    start = lo | 1
    m = np.arange(start, hi, 2, dtype=np.int64)
    if m.size == 0: return (lo, hi, 0, [])
    rem = m.copy(); sig = np.ones_like(m)
    for p in PR:
        first = (-start) % p                      # offset of first multiple of p at or after start
        # multiples of p among odd m: m = start + 2i, need start + 2i = 0 mod p -> i = first * inv(2) mod p
        i0 = (first * pow(2, -1, p)) % p
        idx = np.arange(i0, m.size, p)
        if idx.size == 0: continue
        e = np.zeros(idx.size, dtype=np.int64); r = rem[idx]
        while True:
            mask = (r % p == 0)
            if not mask.any(): break
            r = np.where(mask, r // p, r); e += mask
        rem[idx] = r
        # sigma(p^(2e)) = (p^(2e+1) - 1)/(p - 1)
        emax = int(e.max())
        tab = np.array([(p**(2*k + 1) - 1)//(p - 1) for k in range(emax + 1)], dtype=object)
        fac = tab[e].astype(np.int64) if p**(2*emax + 1) < 2**62 else None
        if fac is None:
            sig[idx] = np.array([int(s) * int(tab[k]) for s, k in zip(sig[idx], e)], dtype=object).astype(np.int64)
        else:
            sig[idx] *= fac
    big = rem > 1
    assert np.all(rem[big] > 10**4)
    sig[big] *= rem[big] * rem[big] + rem[big] + 1
    A = m * m
    D = 2 * A - sig
    ok = (D > 0) & (D % 3 == 0)
    hits = []
    for k in np.nonzero(ok)[0]:
        Dk = int(D[k]); Ak = int(A[k]); h = Dk // 3
        if Ak % h == 0:
            hits.append((int(m[k]), h, Ak // h))
    return (lo, hi, int(m.size), hits)

if __name__ == '__main__':
    los = list(range(LO, HI, SEG))
    tot = 0; nh = 0
    with Pool(4) as pool:
        for lo, hi, n, hits in pool.imap(seg, los):
            tot += n
            for mm, h, a in hits:
                nh += 1
                print('HIT m=%d h=%d a=%d a%%12=%d 3|a=%s' % (mm, h, a, a % 12, a % 3 == 0), flush=True)
            print('SEG %d %d odd=%d' % (lo, hi, n), flush=True)
    print('RANGE LO=%d HI=%d odd_m=%d hits=%d' % (LO, HI, tot, nh))
