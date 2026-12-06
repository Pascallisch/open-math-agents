# Sole odd output l>313: coupling of the forced base-5 block with every other even block.
from fractions import Fraction as F
from sympy import isprime, primerange, integer_nthroot
import math
R = lambda p, m: (p**m - 1)//(p - 1)
# (1) base-5 repunit primes R_n(5), n<=200 (n prime >=7 needed); sanity: R_n(5) never a perfect power (n<=200, exponents 2..40)
reps = [n for n in range(3, 201) if isprime(n) and isprime(R(5, n))]
print('base-5 repunit primes R_n(5), n<=200: n =', reps)
pp = 0
for n in range(3, 201):
    v = R(5, n)
    for q in range(2, 41):
        r, ex = integer_nthroot(v, q)
        if ex: pp += 1
print('perfect powers among R_n(5), 3<=n<=200, exponents 2..40:', pp)
# (2) slice replay of the cited theorems for l = R_n(5), n in {7,11,13}:
#     no odd prime p<10^5, p!=5, prime m>=7 with R_m(p)=l ; no p<10^4 with R_m(p)=l^w, 2<=w<=8.
hits = []
P5 = [p for p in primerange(3, 10**5) if p != 5]
for n in [7, 11, 13]:
    l = R(5, n)
    for w in range(1, 9):
        target = l**w; lim = 10**5 if w == 1 else 10**4
        for p in P5:
            if p >= lim: break
            m0 = int(math.log(target)/math.log(p)) + 1
            for m in (m0 - 1, m0, m0 + 1):
                if m >= 3 and R(p, m) == target: hits.append((n, w, p, m))
print('slice replay hits (n,w,p,m):', hits)
# (3) envelope count. M as in hundredninetyseventh/two-even-exclusion.md with l>=19531.
K2 = 2**33 - 1; L0 = 19531
T = F(4, 3*K2) + F(16, 15*K2**2) + F(2*L0, (2*L0 - 1)*(L0 - 1))
M = F(1)
for p in (3, 7, 31, 127): M *= F(p + 1, p)
for p in (8191, 131071, 524287, 2147483647): M *= F(p**3 + p**2 + p + 1, p**3)
M /= (1 - T)
base = M*F(5, 4)
print('M*(5/4) = %.9f  (< 2: %s)' % (float(base), base < 2))
q = F(10007, 10006); K = 0; val = base
while val < 2:
    val *= q; K += 1
print('even blocks at primes >= 10007 needed: K >=', K, '; so at least', K + 1, 'even exponents in N')
q5 = F(100003, 100002); K5 = 0; val = base
while val < 2:
    val *= q5; K5 += 1
print('if all other even bases exceed 10^5 (e.g. all w=1): K >=', K5)
