# sigma sieve control: odd N <= LIM, 3 | N, with sigma(N) - 2N = E for E = 1..40, listing v3(N); 5 | N allowed
import sys, numpy as np
LIM = int(sys.argv[1])
sig = np.zeros(LIM+1, dtype=np.int64)
for d in range(1, LIM+1, 2): sig[d::d] += d
N = np.arange(LIM+1); ex = sig - 2*N
def v3(n):
    c = 0
    while n % 3 == 0: n //= 3; c += 1
    return c
for E in range(1, 41):
    idx = np.nonzero((N % 2 == 1) & (N % 3 == 0) & (ex == E))[0].tolist()
    if idx: print('E=%d' % E, [(int(n), v3(int(n))) for n in idx])
