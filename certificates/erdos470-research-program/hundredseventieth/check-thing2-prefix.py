"""Independent, no-filter rational prefix traversal and numerical checks, not full census."""
from fractions import Fraction as F
from math import prod
from sympy import primepi
primes=(13,257,293,443); inc=(2,1,1,1); L=8_000_000
threshold=F(2)-F(6,17745*L*L)
todo=[((2,1,1,1),(0,1,2,3))]
survivors=[]; seen=0
def idx(p,a):return F(p**(a+1)-1,(p-1)*p**a)
while todo:
    a,free=todo.pop(); seen+=1
    lower=F(192,105)*prod(idx(p,e) for p,e in zip(primes,a))
    upper=F(192,105)*prod(F(p,p-1) if i in free else idx(p,a[i]) for i,p in enumerate(primes))
    if lower>=2 or upper*F(L,L-1)**2<threshold:continue
    if upper<2:
        survivors.append((a,free));continue
    i,*rest=free
    larger=list(a);larger[i]+=inc[i]
    todo.append((a,tuple(rest)))
    todo.append((tuple(larger),tuple(rest)+(i,)))
assert survivors==[((4,2,2,1),())]
a=survivors[0][0]
T=105*prod(p**e for p,e in zip(primes,a));S=T*F(192,105)*prod(idx(p,e) for p,e in zip(primes,a));assert S.denominator==1
D=2*T-S; assert (T,D)==(7532999210067063915,51616994262)
X=F(2*T,D)
lo=X.numerator//X.denominator;hi=(2*X.numerator)//X.denominator+1
assert (lo,hi)==(291880583,583761168)
assert X.denominator>1 and S>6*(hi-1)
b=[lo-1,320000000,420000000,520000000,hi]
counts=[int(primepi(y)-primepi(x)) for x,y in zip(b,b[1:])]
assert counts==[1439172,5069273,5008208,3168028]
H=10**6
assert F(8,5)*F(H,H-2)**3*(1+F(10,H-2))**3<F(161,100)
assert 2*F(41,42)**2*(1+F(10,H))**3*F(82,5)*(3+F(3,41)**5)<94
print('boxes',seen,'survivor',survivors,'T,D,p bounds',T,D,lo,hi)
print('independent prime counts, not equality tests:',counts,sum(counts))
print('exact small-exterior-exponent constants checked')
