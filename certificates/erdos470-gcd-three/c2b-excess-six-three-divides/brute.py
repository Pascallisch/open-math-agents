# sigma sieve over N <= LIM; lists odd N with 3|N, 5 not dividing N and sigma(N) - 2N = E for E in 2..10
import sys, numpy as np
LIM = int(sys.argv[1]); ALLOW5 = len(sys.argv) > 2
sig = np.zeros(LIM+1, dtype=np.int64)
for d in range(1, LIM+1, 2): sig[d::d] += d     # odd divisors suffice for odd N
N = np.arange(LIM+1); ex = sig - 2*N
for E in range(2, 11):
    idx = np.nonzero((ex == E) & (N % 2 == 1) & (N % 3 == 0) & ((N % 5 != 0) | ALLOW5))[0]
    print('E=%d' % E, idx.tolist())
