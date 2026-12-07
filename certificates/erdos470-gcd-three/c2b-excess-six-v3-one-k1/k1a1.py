# Control enumeration for the one-odd-prime profile k = 1, a = 1 of 2 sigma(M) = 3(M + 1):  M = p n^2, p prime, p not | n.
# Exact identity: with s = sigma(n^2), Delta = 3n^2 - 2s, (S) holds iff Delta >= 1, Delta | 3(n^2 - 1) and
# p = 3(n^2 - 1)/Delta - 1 is a prime not dividing n.  All odd n <= NMAX are tried (3 | n and 5 | n allowed, as controls).
import sys
import numpy as np
from sympy import isprime, factorint, divisor_sigma
NMAX = int(sys.argv[1])
spf = np.zeros(NMAX+1, dtype=np.int64)
for i in range(2, NMAX+1):
    if spf[i] == 0: spf[i::i][spf[i::i] == 0] = i
def v(p, x):
    c = 0
    while x % p == 0: x //= p; c += 1
    return c
hits = 0
for n in range(1, NMAX+1, 2):
    s = 1; m = n
    while m > 1:
        q = int(spf[m]); e = 0
        while m % q == 0: m //= q; e += 1
        s *= (q**(2*e+1) - 1)//(q - 1)
    D = 3*n*n - 2*s
    if D <= 0 or (3*(n*n - 1)) % D: continue
    p = 3*(n*n - 1)//D - 1
    if p < 2 or n % p == 0 or not isprime(p): continue
    M = p*n*n; hits += 1
    assert 2*int(divisor_sigma(M)) == 3*(M + 1)
    chk = [p % 8 == 7, D % 2 == 1, v(2, p + 1) == v(2, n*n - 1)]
    if n % 3:
        if s % 3: chk += [p % 9 == 8, M % 3 == 2]
        if p % 3 == 1: chk += [s % 9 == 6]
    print(n, dict(factorint(n)), 'p=%d' % p, 'Delta=%d' % D, 'M=%d' % M, 'I(n^2)=%.6f' % (s/n/n), 'checks', all(chk), chk)
print('NMAX', NMAX, 'hits', hits)
