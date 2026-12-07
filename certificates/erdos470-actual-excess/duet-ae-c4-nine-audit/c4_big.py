# AE-C4: the two prefixes whose p-range passes 10^8 (listed as BIG by c4_nine.py), scanned exactly over all admissible
# primes p in (lo, hi] with gmpy2.next_prime; same terminal test as c4_nine.run_unit.
import sys, re, glob
import gmpy2
from gmpy2 import mpz, isqrt, is_prime
from c4_nine import ok_prime
for line in sorted(l for f in glob.glob('units/*.out') for l in open(f) if l.startswith('BIG')):
    m = re.match(r'BIG (\d+),(\d+) a=(\d+) b=(\d+) s7=(\d+) lo=(\d+) hi=(\d+)', line)
    s1, s2, a, b, s7, lo, hi = [mpz(t) for t in m.groups()]
    d = b - a; M = a * b - 157 * d
    assert hi == (a + isqrt(M)) // d and lo == max(s7, a // d)
    p = gmpy2.next_prime(lo); tested = 0; hits = []
    while p <= hi:
        if ok_prime(int(p)):
            tested += 1
            g = d * p - a
            if M % g == 0:
                r = M // g + a
                if r % d == 0:
                    q = r // d
                    if q > p and ok_prime(int(q)) and is_prime(q) and a * (p + 1) * (q + 1) == b * p * q + 157: hits.append((p, q))
        p = gmpy2.next_prime(p)
    print('BIGDONE unit=%d,%d s7=%d range=(%d,%d] ints=%d admissible_primes_tested=%d hits=%s' % (s1, s2, s7, lo, hi, hi - lo, tested, hits), flush=True)
