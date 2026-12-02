"""Replay one product that passes both successor congruences in the native scan."""
from fractions import Fraction
from math import gcd, isqrt

M = 815634435
S = 2*M-6
x, y, z = 840322051, 861596027, 1701918079
E = 2517552510
R = 6569041610689900261


def verify():
    assert all(all(p%q for q in range(2,isqrt(p)+1)) for p in (x,y,z))
    k = E-M-x-y
    d = z-x-y
    assert (k,d)==(-3,1) and E<3*x and E%36 in (6,30)
    assert (E+1)*(E+3)<=R<=11974668710057569169

    v = M*x*y*z
    A = S*(x+1)*(y+1)*(z+1)
    D = 2*v-A
    assert D>0
    g = gcd(2*M*x,16*S*(x+1))
    N = 16*S*(x+1)//g
    residue = (-E//g)*pow((2*M*x//g)*y*z,-1,N)%N
    assert E%g==0 and R%N==residue
    assert (2*M*x*(x+d-1)*R-(M+x+k-1))%(y+1)==0
    assert (2*M*x*(x+d+1)*R+(M+k-d-1))%(z+1)==0

    # Any completion R=wt must satisfy D*R+E=A*(w+t+1).
    pair_sum = Fraction(D*R+E,A)-1
    assert pair_sum == Fraction(9898710773774333393157373,2036619246818592)
    assert pair_sum.denominator > 1
    # It also fails the arithmetic-geometric mean bound for positive roots.
    assert pair_sum**2 < 4*R
    print('x, y, z, E, product',x,y,z,E,R)
    print('Fixed modulus and both successor congruences passed.')
    print('Required sum of the last two primes',pair_sum)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    verify()
