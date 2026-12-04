"""Exact boundary checks and positive controls for the two terminal congruences."""
from math import gcd, isqrt, prod
from sympy import nextprime
factors=((3,7),(7,3),(13,4),(19,3))
H=prod(p**a for p,a in factors)
S=prod((p**(a+1)-1)//(p-1) for p,a in factors)
r=int(nextprime(1205257))
R,P=3600000,250669916
h=H*r
s=S*(r+1)
assert (H,S,r)==(146952546135759,293904846080000,1205287)
assert S*R**3 <= 2*H*(R-1)**3
assert 2*h>s and (2*h+s)//(2*h-s)==250648290<P
assert gcd(H,2*S)==1 and prod((4096,625,41,181,30941))==2*S
area=S*(R+1)*(P+1)//2
cap=isqrt(area)+1
assert cap==364158788041069 and cap*(cap+1)>area
for b in (2,3,4):
    h=H*r**b;s=S*sum(r**i for i in range(b+1))
    assert 2*h>s
    print('initial deficiency',b,2*h-s)
for h,s,r,p,q in [(54183,89618,7,31,41),(24283,38980,7,19,29),(86953,146752,13,19,23)]:
    # Deliberately prescribed coefficient pairs for the algebraic identity.
    power=q*q
    unit=power+q+1
    assert s*(r+1)*(p+1)*unit-2*h*r*p*power==2
    z,rem=divmod(s*(r+1)*(p+1)//2+q-1,power)
    assert rem==0 and gcd(q,2*s*h)==1
    assert (q-1)*pow(power,-1,2*s)%(2*s)==z%(2*s)
    assert q*pow(unit,-1,h)%h==z%h
    xy=(z*unit-q)//h
    xs=2*(z*power-q+1)//s-xy-1
    assert (xy,xs)==(r*p,r+p)
    print('positive terminal control',r,p,q,'z',z)
