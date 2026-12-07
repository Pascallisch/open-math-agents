"""Check the rational numerical endpoint inequalities at X=2^360."""
from fractions import Fraction as F
from math import prod

def power(a,b):
    assert 360*a%b==0
    return F(2)**(360*a//b)

sq=28*power(-1,12)+192*power(-1,4)
cub1=8*power(-1,5)+4*power(-1,15)+8*power(-2,3)
cub2=F(1,16)+power(-1,15)
delta=4*power(-1,9)+52*power(-4,9)+68*power(-1,6)
for tag, quantity, limit in [
    ('square quotient',sq,1),('cubic first',cub1,F(1,2)),('cubic second',cub2,F(1,2)),
    ('quartic integer error',delta+18*power(-4,9),1),('quartic lower terms',91*power(-5,36),1),
    ('quartic upper ratio',59*power(-1,36),1),
]:
    assert quantity<limit
    print(tag,'strict upper bound verified')
# Powers after clearing all real roots and physical denominators.
assert 4096**21==2**252 and 360*119==42840 and 3*119//7==51
assert 4096*2**2040==2**2052 and 4096**3*2**17==2**53
# A genuine rational two-square crossing.
from math import gcd
p,q,A,B=5,7,16,23
D=B-A
ell=D*p-B
L=ell*(p+1)+D
u=B*p*p-L*q
sg=lambda r,k:sum(r**i for i in range(k+1))
C=A*sg(p,2)*sg(q,2)-B*p*p*q*q
assert gcd(p*q,B)==gcd(A,B)==1 and C>0
assert A*sg(p,1)*sg(q,2)<B*p*q*q and A*sg(p,2)*sg(q,1)<B*p*p*q
s=ell+D
assert u*q*q==A*sg(p,2)+C*(q-1)
assert (ell**3*u+s*s*(D*s+ell*ell))%L==0
print('actual (2,2) rational input',p,q,A,B,C,L,u)
