from fractions import Fraction as Q
from math import prod
ms = (3,7,31,127)
base = prod(Q(p,p-1) for p in ms)
tail=Q(4,3*(2**11-2))
def exp_upper(t):
    assert 0<=t<3
    return 1+t+t*t/(2*(1-t/3))
def show(label,c,t):
    U=c*exp_upper(t)
    assert U<2
    display=(10**9*U.numerator+U.denominator-1)//U.denominator
    print(label, 'index strictly below', f'{display//10**9}.{display%10**9:09d}')
    return U
assert show('uniform',base,tail+Q(1,12)+Q(169,168**2))<Q(1994283,10**6)
def f(t):
    return (1-t)**-2-(1-t*t)**-2
for label,m,c in [('general pair',24,base),('3-free pair',6,base*Q(2,3)),
    ('gcd pair',12,prod(Q(p+1,p) for p in ms))]:
    B=m**4
    t=tail+Q(B,B-1)*(Q(B,B-1)**2-1)+f(Q(1,m))+f(Q(1,m*m))
    show(label,c,t)
