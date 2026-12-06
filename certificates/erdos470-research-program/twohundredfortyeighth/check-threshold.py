"""Rational proof of the 4.22 floor. Decimal values below are display only."""
from fractions import Fraction as Q
from decimal import Decimal as D, localcontext

def log_bounds(a):
    assert a>=1
    s=(a-1)/(a+1)
    L=2*sum(s**(2*j+1)/Q(2*j+1) for j in range(20))
    return L,L+2*s**41/(41*(1-s*s))

z,Z=log_bounds(Q(211,200))
l2,L2=log_bounds(Q(2))
l32,L32=log_bounds(Q(3,2))
G_upper=Z/2-l2*l2/24-l32*l32/48-(2*l2*z+z*z)/32+Z**3/384

# log[t/(2(t-2))]/t decreases and is nonnegative on [3,4].
# Right-endpoint sum gives a lower bound; 1/24 is rho^2/6 at rho=1/2.
mesh=64
lower=Q(0)
for i in range(1,mesh+1):
    t=3+Q(i,mesh)
    lower+=log_bounds(t/(2*(t-2)))[0]/t
D_lower=lower/(24*mesh)
assert G_upper < Q(5,8)*D_lower
with localcontext() as c:
    c.prec=28
    show=lambda q:D(q.numerator)/D(q.denominator)
    print("Upper G(4.22)−log2:",show(G_upper))
    print("Lower strict profile gap:",show(Q(5,8)*D_lower))
    print("Rational separation proved:",show(Q(5,8)*D_lower-G_upper))
