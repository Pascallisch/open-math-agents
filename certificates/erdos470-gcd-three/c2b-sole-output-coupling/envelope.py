# Exact envelope count for sole odd output l>313 without assuming which even base is small.
# Case A: one even base p0<10^4 (then l=R_m(p0) prime, m>=7 prime, so l>=R_7(3)=1093); correction <=5/4.
# Case B: no even base below 10^4.  In both cases every other even base is >=10007.
from fractions import Fraction as F
from sympy import isprime
def M(L0):
    K2 = 2**33 - 1
    T = F(4, 3*K2) + F(16, 15*K2**2) + F(2*L0, (2*L0 - 1)*(L0 - 1))
    v = F(1)
    for p in (3, 7, 31, 127): v *= F(p + 1, p)
    for p in (8191, 131071, 524287, 2147483647): v *= F(p**3 + p**2 + p + 1, p**3)
    return v/(1 - T)
def need(base, q=F(10007, 10006)):
    K = 0
    while base < 2: base *= q; K += 1
    return K
assert isprime(1093) and (3**7 - 1)//2 == 1093
# smallest R_m(p) prime with p odd prime<10^4, m>=7 prime: the minimum is at p=3,m=7 since R_m(p)>p^(m-1)>=3^6
A = M(1093)*F(5, 4); B = M(317)
corr = {3: F(3,2)/F(4,3), 5: F(5,4), 7: F(7,6)/F(8,7)}
print('largest small-base correction', max(corr.values()))
print('Case A: M*(5/4) = %.9f, other even blocks needed K >= %d' % (float(A), need(A)))
print('Case B: M       = %.9f, even blocks needed K >= %d' % (float(B), need(B)))
