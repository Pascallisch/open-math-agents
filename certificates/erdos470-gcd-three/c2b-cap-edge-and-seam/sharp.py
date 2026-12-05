import numpy as np
from sympy import divisors, primerange
H = 906465; divs = divisors(H); sig = sum(divs); s = sig - H
A = np.zeros(s + 1, dtype=bool); A[0] = True
for d in divs[:-1]:
    A[d:] |= A[:-d].copy()
Sig = np.zeros(sig + 1, dtype=bool); Sig[:s + 1] = A; Sig[H:H + s + 1] |= A
Avals = np.flatnonzero(A[:200])
for q in list(primerange(s - 230, s + 60)):
    X = 120 * q + sig
    B = np.zeros(X + 1, dtype=bool)
    for v in Avals:
        st = q * int(v)
        if st > X: break
        e = min(X + 1, st + sig + 1); B[st:e] |= Sig[:e - st]
    h = [int(x) for x in np.flatnonzero(~B[:X + 1 - sig])]
    adj = any(b - a == 1 for a, b in zip(h, h[1:]))
    print(q, "q-(s-183)=", q - (s - 183), "holes", len(h), "first", h[:12], "adjacent" if adj else "")
