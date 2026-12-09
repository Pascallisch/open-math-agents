import sys; sys.path.insert(0,'../p27')
from core1 import A_of
import gmpy2
from fractions import Fraction as Fr
for b in [1,2,3,4,6,9,13,40,200]:
    A,s,D=A_of(b); T=Fr(int(s),int(D))
    print(b, 'floor(s/D)=', T.numerator//T.denominator, ' {s/D}=%.6f'%(float(T-T.numerator//T.denominator)), 'first prime >s/D:', int(gmpy2.next_prime(T.numerator//T.denominator)))
