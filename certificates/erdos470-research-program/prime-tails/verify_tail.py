"""Independent segmented prime sieve and progression replay at decimal fixed precision."""
from hashlib import sha256
from math import isqrt
from pathlib import Path
import gzip
import sys
import numpy as np

Y, Z = 40_000_000, 1_000_000_000
UNIT = 10**12
LIMIT = 250_000_000
DIGEST = "4c75e06aca4e71f9dd59c6418c3b811a56389705c8767edfa07b6de9caa60325"

def primes_through(n):
    primes = np.ones(n + 1, dtype=bool)
    primes[:2] = False
    for p in range(2, isqrt(n) + 1):
        if primes[p]:
            primes[p*p::p] = False
    return np.flatnonzero(primes)

def sieve_envelope():
    base = primes_through(isqrt(Z))
    # Apply Euler's criterion for the two odd factors exactly once per residue.
    chi = {p: np.array([pow(i, (p - 1)//2, p) == 1 for i in range(p)])
           for p in (7, 4159)}
    correction = total = kept = 0
    for lo in range(Y+1, Z+1, 2_000_000):
        hi = min(Z+1, lo+2_000_000)
        mask = np.ones((hi-lo+1)//2, dtype=bool)
        for p in base[1:]:
            if p*p >= hi:
                break
            start = max(p*p, lo + (-lo % p))
            if start % 2 == 0:
                start += p
            mask[(start-lo)//2::p] = False
        q = 2*np.flatnonzero(mask)+lo
        total += q.size
        # A positive product of three signs means zero or two negatives.
        positive = (q%8 == 1) | (q%8 == 7)
        selected = q[positive ^ chi[7][q%7] ^ chi[4159][q%4159]]
        kept += selected.size
        correction += int(np.sum((UNIT-1)//selected + 1 - UNIT//Z))
    return total, kept, correction

def replay(archive):
    assert sha256(archive.read_bytes()).hexdigest() == DIGEST
    n = (LIMIT-11)//20+1
    upper = np.zeros(n, dtype=np.int64)
    admissible = np.ones(n, dtype=bool)
    for q in (5, 11, 17):
        # Euler's theorem gives a period in j; no discrete logarithm needed here.
        period = q*(q-1)
        for j in range(period):
            if pow(137, 12+20*j, q*q) == 58226 % (q*q):
                admissible[j::period] = False
    count = 0
    with gzip.open(archive, 'rt') as rows:
        for row in rows:
            q, order, j = map(int, row.split())
            count += 1
            if q <= 150 and q not in (67, 73, 107):
                admissible[j::order] = False
            else:
                upper[j::order] += (UNIT-1)//q + 1
    total, kept, correction = sieve_envelope()
    print('archive rows, sieved primes, selected primes, scaled correction:', count, total, kept, correction)
    maximum = -1
    position = -1
    for a in range(0,n,100_000):
        b = min(n,a+100_000)
        j = np.arange(a,b)
        e = 20*j+11
        val = upper[a:b] + correction + (UNIT//Z)*((21+2*(e+1))//14)
        val[~admissible[a:b]] = -1
        i = int(val.argmax())
        if val[i] > maximum:
            maximum, position = int(val[i]), int(e[i])
    print('remaining, peak, scale, exponent:', int(admissible.sum()), maximum, UNIT, position)
    assert maximum * 935 < UNIT * 113

if __name__ == '__main__':
    replay(Path(sys.argv[1]))
