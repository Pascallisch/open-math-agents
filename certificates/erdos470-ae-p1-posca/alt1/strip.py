"""Exact check of the strip s/D < p <= s/D+1 for b<=400: the unique integer there, its factorisation of small factors, and L sign."""
import sys; sys.path.insert(0,'../p27')
from core1 import A_of
from fractions import Fraction as Fr
from gmpy2 import is_prime
from collections import Counter
cnt=Counter(); primes=[]
for b in range(1,401):
    A,s,D=A_of(b); T=Fr(int(s),int(D)); m=T.numerator//T.denominator+1
    assert T < m <= T+1
    L=D*m-2*A
    pr=bool(is_prime(m))
    if pr: primes.append((b,int(m),int(L)))
    small=[q for q in [3,5,7,11,13] if m%q==0]
    cnt[(tuple(small), int(L>0))]+=1
print(cnt); print('primes in strip:',primes)
