# Controls: odd M <= LIM with 2 sigma(M) = 3 (M + 1)  (no coprimality imposed), with M mod 4, 3|M, 5|M, squareness
import sys, numpy as np
from math import isqrt
from sympy import factorint
LIM = int(sys.argv[1])
sig = np.zeros(LIM+1, dtype=np.int64)
for d in range(1, LIM+1, 2): sig[d::d] += d
M = np.arange(LIM+1)
idx = np.nonzero((M % 2 == 1) & (2*sig == 3*(M+1)))[0].tolist()
for m in idx: print(m, dict(factorint(m)), 'M%4=', m % 4, 'square=', isqrt(m)**2 == m)
print('count', len(idx))
