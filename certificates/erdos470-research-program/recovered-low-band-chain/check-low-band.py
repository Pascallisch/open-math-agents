"""Exact checks for the margins in the recovered low-band argument."""
from fractions import Fraction as Q
from math import gcd

W0=140289176831443395
u=Q(393,W0) # replace 393/W by its upper bound
assert Q(1,2)*(1-u)>Q(499,1000)
assert Q(106)/(105-Q(2)/(1-u))<Q(103,100)
assert Q(106)/(105-Q(1)/(1-u))<Q(102,100)
assert Q(107,105)<Q(102,100)
assert Q(3)/(105-Q(104)/(1-u))<Q(3001,1000)
for n,b in [(101,5),(97,10)]:
    U=Q(b)/(105-Q(n)/(1-u))
    assert U<Q(1251,1000)
    assert 3*(U-1+u)<1-u
assert sum(gcd(j,210)==1 for j in range(420))==96
assert Q(102,100)*(Q(1,105)+Q(381,W0))+Q(92,W0)*(Q(21,1000)+Q(1,W0))<Q(1,100)
assert (1-u)**105*(1-Q(210,W0))>Q(99,100)
assert 105-Q(104)/(1-u)-Q(20,W0)-Q(1,W0**103)>0
# In x=1/W, subtract 1/(W+40894) from the reciprocal
# lower bound and multiply by W/x. The result decreases in x.
x=Q(1,W0)
assert Q(40894)/(1+40894*x)-Q(104*393)/(1-393*x)-20-x**102>0
print("Exact reciprocal, center and shell margins pass.")
L=393401
assert 8064*L*L**26822 < (8633*L-1)*(L-1)**26822
for ell,r in [(89,28),(97,82)]:
    assert (8064*r+1)%ell==0
    assert pow(r,(ell-1)//2,ell)==ell-1
print("Folded-cofactor rank lower bound and both forced signs pass.")
