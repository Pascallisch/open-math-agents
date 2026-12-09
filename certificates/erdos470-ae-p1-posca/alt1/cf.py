"""Continued fraction of theta = 2A/D.  rho ~ s/D + 2As/(D L), L = D(p - theta).
If theta is extremely close to an integer, L can be tiny for p = round(theta) and candidate r huge.
Check distance of theta to nearest integer, exactly."""
import sys; sys.path.insert(0,'../p27')
from core1 import A_of
from fractions import Fraction as Fr
from gmpy2 import mpz
def cf(fr, n=25):
    out=[]
    for _ in range(n):
        i=fr.numerator//fr.denominator; out.append(int(i))
        fr=fr-i
        if fr==0: break
        fr=1/fr
    return out
for b in [1,2,3,4,6,9,13,40]:
    A,s,D=A_of(b)
    th=Fr(2*int(A),int(D)); T=Fr(int(s),int(D))
    d=th-th.numerator//th.denominator
    near=min(d,1-d)
    print(b,'theta-T=',th-T,' dist(theta,Z)=%.6g'%float(near),' cf(theta)[:18]=',cf(th,18))
