# brute check of nfloor.py on odd N <= LIM coprime to 15 (rules and leaf filters recomputed from factorint)
import sys
from fractions import Fraction as F
from sympy import factorint
LIM = int(sys.argv[1]); KAPPA = F(sys.argv[2]); TL = [5, 7, 11, 13]
def v(t, n):
    c = 0
    while n % t == 0: n //= t; c += 1
    return c
c1 = 0; c2 = 0
for N in range(1, LIM+1, 2):
    if N % 3 == 0 or N % 5 == 0: continue
    f = factorint(N); ok = True; par = 0; sig = 1
    for l, a in f.items():
        if l % 3 == 2 and a % 2: ok = False; break
        if l % 3 == 1 and a % 3 == 2: ok = False; break
        if l % 3 == 1 and a % 3 == 1: par += 1
        sig *= (l**(a+1)-1)//(l-1)
    if not ok or par % 2 == 0 or F(sig, N) <= 2*KAPPA: continue
    c1 += 1
    s2 = sum(v(2, l+1) + v(2, a+1) - 1 for l, a in f.items() if a % 2)
    if s2 == v(2, N+3) + 1 and all(v(t, sig) == v(t, N+3) for t in TL): c2 += 1
print('brute', KAPPA, c1, c2)
