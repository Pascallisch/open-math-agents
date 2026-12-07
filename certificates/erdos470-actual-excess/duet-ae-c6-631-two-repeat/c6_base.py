# AE-C6 base (Claude Duet): copy of aec4/c4_nine.py with Q0 = 317^4 * 631 (A0, B0) and 631 added to the singleton prune.
# AE-C4 (Claude Duet): independent reconstruction of the nine-singleton lane of the 317^4 branch.
# Target: 104 sigma(Q) = 105 Q + 157 with Q = 317^4 s1 s2 ... s9, 942 < s1 < ... < s9 primes, 631 absent.
# Written from the equation alone (no code shared with Posca's ae9.py / levels9.py).
# Node after a prefix S: a = 104 sigma(317^4) prod(s+1), b = 105 * 317^4 * prod(s).  With m >= 1 primes still to come:
#   (N1) a < b  [else a prod(t+1) - b prod(t) > 157];  d = b - a.
#   (N2) next prime s (m to come, s first):  s > last,  d s > a (only needed when m >= 2, it is N1 at the child),
#        and a (s+1)^m > b s^m (the m new factors are < (1+1/s)^m, strictly when m >= 2).
#   Terminal (m = 2, primes p < q): (d p - a)(d q - a) = M := a b - 157 d, both factors positive, so
#        p in ( max(s7, a/d), (a + isqrt(M))/d ],  q = (M/(dp - a) + a)/d.
# Prunes on every prime s (exact consequences of the target, re-derived): 105Q + 157 is prime to 3, 5, 7, 157, 317
#   (Q is 317^4 times primes > 942), and 104 sigma(Q) = 105Q + 157, so (s + 1) is prime to 3*5*7*157*317;
#   with s prime > 3 this forces s = 1 (mod 3).
# Usage: python3 c4_nine.py MODE UNITFILE_OR_RANGE ...   (see main)
import sys, math, time
from math import gcd
import gmpy2
from gmpy2 import mpz, isqrt, is_prime
import numpy as np
sys.set_int_max_str_digits(0)
S4 = 1 + 317 + 317**2 + 317**3 + 317**4
A0 = mpz(104 * S4 * 632); B0 = mpz(105 * 317**4 * 631)   # AE-C6: 631 at exponent 1
PR = 3 * 5 * 7 * 157 * 317 * 631
def ok_prime(s): return s % 3 == 1 and gcd(s + 1, PR) == 1 and s != 631
PMAX = 10**8
def sieve(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n**0.5) + 1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]
_P = sieve(PMAX)
_P = _P[_P > 942]
_P = _P[(_P % 3 == 1) & ((_P + 1) % 5 != 0) & ((_P + 1) % 7 != 0) & ((_P + 1) % 157 != 0) & ((_P + 1) % 317 != 0) & ((_P + 1) % 631 != 0) & (_P != 631)]
PL = [int(p) for p in _P]
import bisect
def primes_from(lo):
    """admissible primes > lo, in increasing order (list, then next_prime beyond PMAX)"""
    i = bisect.bisect_right(PL, lo); n = len(PL)
    while i < n:                     # index walk: no copy of the list (v2)
        yield PL[i]; i += 1
    p = max(lo, PL[-1])
    while True:
        p = int(gmpy2.next_prime(p))
        if ok_prime(p): yield p
def children(a, b, last, m):
    """primes s > last admissible as the next prime with m primes still to come (s included)"""
    d = b - a
    lo = last
    if m >= 2: lo = max(lo, a // d)          # need d s > a  ->  s >= a//d + 1
    for s in primes_from(lo):
        if a * (s + 1)**m <= b * s**m: break  # monotone: (1+1/s)^m decreases in s
        if m >= 2 and d * s <= a: continue
        yield s

K157 = 157   # the constant of the target; changed only by the planted control c4_control.py

def run_unit(unit):
    s1, s2 = unit
    t0 = time.time()
    st = dict(prefixes=0, empty=0, ints=0, primes_tested=0, big=0, Mle0=0, hits=0)
    bigs = []; hits = []
    a1 = A0 * (s1 + 1); b1 = B0 * s1
    a2 = a1 * (s2 + 1); b2 = b1 * s2
    def rec(a, b, last, depth):
        if depth == 7:
            st['prefixes'] += 1
            d = b - a
            M = a * b - K157 * d
            if M <= 0: st['Mle0'] += 1; return
            lo = max(last, a // d)                 # p > s7 and d p > a
            hi = (a + isqrt(M)) // d
            if hi <= lo: st['empty'] += 1; return
            st['ints'] += int(hi - lo)
            if hi > PMAX: st['big'] += 1; bigs.append((int(a), int(b), last, int(lo), int(hi))); return
            i = bisect.bisect_right(PL, int(lo)); j = bisect.bisect_right(PL, int(hi))
            for p in PL[i:j]:
                g = d * p - a
                if M % g == 0:
                    r = M // g + a
                    if r % d == 0:
                        q = r // d
                        if q > p and ok_prime(int(q)) and is_prime(q):
                            if a * (p + 1) * (q + 1) == b * p * q + K157:
                                st['hits'] += 1; hits.append((p, int(q)))
            st['primes_tested'] += j - i
            return
        m = 9 - depth
        for s in children(a, b, last, m):
            rec(a * (s + 1), b * s, s, depth + 1)
    if a2 < b2: rec(a2, b2, s2, 2)
    return unit, st, bigs, hits, time.time() - t0

def units():
    u = []
    for s1 in children(A0, B0, 942, 9):
        for s2 in children(A0 * (s1 + 1), B0 * s1, s1, 8): u.append((s1, s2))
    return u

if __name__ == '__main__':
    from multiprocessing import Pool
    U = units()
    sel = U[int(sys.argv[1]):int(sys.argv[2])] if len(sys.argv) > 2 else U
    nproc = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    tot = dict(prefixes=0, empty=0, ints=0, primes_tested=0, big=0, Mle0=0, hits=0)
    import os
    os.makedirs('units', exist_ok=True)
    done = set()
    for fn in os.listdir('units'):
        if fn.endswith('.out'): done.add(tuple(int(t) for t in fn[:-4].split('_')))
    todo = [u for u in sel if u not in done]
    print('units selected=%d already done=%d to run=%d' % (len(sel), len(sel) - len(todo), len(todo)), flush=True)
    with Pool(nproc) as pool:
        for unit, st, bigs, hits, sec in pool.imap_unordered(run_unit, todo):
            with open('units/%d_%d.out.tmp' % unit, 'w') as fh:
                fh.write('UNIT %d,%d secs=%.1f %s\n' % (unit[0], unit[1], sec, st))
                for bg in bigs: fh.write('BIG %d,%d a=%d b=%d s7=%d lo=%d hi=%d\n' % ((unit[0], unit[1]) + bg))
                for h in hits: fh.write('HIT %d,%d p=%d q=%d\n' % (unit[0], unit[1], h[0], h[1]))
            os.replace('units/%d_%d.out.tmp' % unit, 'units/%d_%d.out' % unit)
            print('UNIT %d,%d secs=%.1f %s' % (unit[0], unit[1], sec, st), flush=True)
            for bg in bigs: print('BIG %d,%d a=%d b=%d s7=%d lo=%d hi=%d' % ((unit[0], unit[1]) + bg), flush=True)
            for h in hits: print('HIT %d,%d p=%d q=%d' % (unit[0], unit[1], h[0], h[1]), flush=True)
            for k in tot: tot[k] += st[k]
    print('TOTAL units=%d %s' % (len(sel), tot), flush=True)
