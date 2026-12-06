# Brute check of floor3.py semantics on odd m <= 3e7, at test scalings KAPPA of the thresholds.
import sys
from fractions import Fraction as F
from sympy import factorint, primerange
S12 = [t for t in primerange(13, 10**4) if t % 12 == 1]
S13 = [t for t in S12 if t % 8 == 5]; S1 = [t for t in S12 if t % 8 == 1]
def Jof(m, K):
    a = [t for t in S13 if m % t][:2]; b = [t for t in S1 if m % t][:3]
    best = max(F((a[0]+1)*(a[1]+1)*(b[0]+1), a[0]*a[1]*b[0]), F((b[0]+1)*(b[1]+1)*(b[2]+1), b[0]*b[1]*b[2]))
    return 2/best*K
for K in (F('0.8'), F('0.85')):
    c = 0
    for m in range(1, 30000001, 2):
        if m % 3 == 0 or m % 5 == 0: continue
        f = factorint(m); ok = True; par = 0; I = F(1)
        for l, e in f.items():
            if l % 3 == 1:
                if e % 3 == 1: ok = False; break
                if e % 3 == 2: par += 1
        if not ok or par % 2: continue
        for l, e in f.items(): I *= F(l**(2*e+1)-1, (l-1)*l**(2*e))
        if Jof(m, K) < I < 2: c += 1
    print('brute', K, c)
