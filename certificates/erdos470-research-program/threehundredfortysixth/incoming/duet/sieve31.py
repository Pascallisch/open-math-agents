# sigma sieve: odd N <= LIM with v3(N) = 1 and sigma(N) - 2N = E (E = 1..10); ALLOW5 decides whether 5 | N is kept
import sys, numpy as np
LIM = int(sys.argv[1]); ALLOW5 = len(sys.argv) > 2
sig = np.zeros(LIM+1, dtype=np.int64)
for d in range(1, LIM+1, 2): sig[d::d] += d
N = np.arange(LIM+1); ex = sig - 2*N
m = (N % 2 == 1) & (N % 3 == 0) & (N % 9 != 0) & ((N % 5 != 0) | ALLOW5)
for E in range(1, 11): print('E=%d' % E, np.nonzero(m & (ex == E))[0].tolist())
