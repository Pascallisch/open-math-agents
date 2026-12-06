# Independent control: odd abundant N <= 10^7 with E <= 160 of the form A p^3 q^2 (exact exponents, A deficient, A < 20000).
import numpy as np
from sympy import factorint
LIM = 10**7
sig = np.zeros(LIM+1, dtype=np.int64)
for k in range(1, LIM+1, 2): sig[k::2*k] += k
for N in range(1, LIM+1, 2):
    E = int(sig[N]) - 2*N
    if not (0 < E <= 160): continue
    f = factorint(N)
    for p, a in f.items():
        for q, b in f.items():
            if p != q and a == 3 and b == 2:
                A = N // (p**3*q*q)
                if 2*A > int(sig[A]) and A <= 20000: print('E=%d N=%d A=%d p=%d (cubed) q=%d (squared)' % (E, N, A, p, q))
