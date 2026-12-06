from fractions import Fraction as F
from math import isqrt,prod
def palette(x):
    q=x+1
    for p in (2,3):
        while q%p==0:q//=p
    return q==1 and all(x%d for d in range(2,isqrt(x)+1))
r=[x for x in range(5001,23328,2) if palette(x)]
assert r==[6143,6911,8191,8747,13121,15551,23327]
K=55335*prod(r)
Q=F(499,1500)*K
B=K*Q**2
assert Q>266*10**30 and B>568*10**95
print('first seven allowed exterior primes',r)
print('failed-prefix floor',K)
print('first failed prime > 2.66e32; N > 5.68e97 in the no-excess-six-divisor branch')
