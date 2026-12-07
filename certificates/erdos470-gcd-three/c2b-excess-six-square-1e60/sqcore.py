# Exploratory: odd squares A = m^2 (m odd, m <= MMAX) that are deficient with D = 2A - sigma(A), 3 | D and h = D/3 | A.
# Then a = A/h, S = sigma(A)/h = 2a - 3 (normalized deficiency d = 3).  R379's two-singleton profile needs a = 7, 11 mod 12.
import sys
import numpy as np
from sympy import factorint
MMAX = int(sys.argv[1])
spf = np.zeros(MMAX+1, dtype=np.int64)
for i in range(2, MMAX+1):
    if spf[i] == 0: spf[i::i][spf[i::i] == 0] = i
hits = 0
for m in range(3, MMAX+1, 2):
    s = 1; x = m
    while x > 1:
        q = int(spf[x]); e = 0
        while x % q == 0: x //= q; e += 1
        s *= (q**(2*e+1) - 1)//(q - 1)
    A = m*m; D = 2*A - s
    if D <= 0 or D % 3: continue
    h = D//3
    if A % h: continue
    a = A//h; hits += 1
    print(m, dict(factorint(m)), 'h=%d a=%d a%%12=%d' % (h, a, a % 12))
print('MMAX', MMAX, 'hits', hits)
