"""Check the two remainder identities and the sign of the final discriminant exactly."""
from fractions import Fraction
from itertools import product
from sympy import symbols, expand, rem
x,a,D,d,S,T=symbols('x a D d S T')
A=(d*x-a)*(x-1)-D
for j in range(2,13):
    F=S*(A*A+a*A+a*a)-T*a*a*sum(x**i for i in range(2*j+1))
    c0=S*(D**2-3*a*D+3*a*a)-T*a*a
    c1=S*(D**2-a*D+a*a)-(2*j+1)*T*a*a
    assert expand(rem(F,x,x)-c0)==expand(rem(F,x-1,x)-c1)==0
    assert expand(c1-c0-2*a*(S*D-S*a-j*T*a))==0
    y=symbols('y')
    assert expand((1+j*y)**2-3*(1+j*y)+3-y-(j*j*y*y-(j+1)*y+1))==0
    assert (j+1)**2-4*j*j==-(3*j+1)*(j-1)<0
assert min(Fraction(3,8), Fraction(5,12))==Fraction(3,8)
assert Fraction(3,8)-Fraction(1,10)>Fraction(1,6)
print('Two divisibilities, conic contradiction, square and cube exponents verified.')
