from fractions import Fraction as F
from math import isqrt,prod

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

C=585
S=1092
s=S-C
A=475
D0=2
V=[p for p in range(437,874) if prime(p)][:37]
B1=prod(V+[1327])
SB1=prod(q+1 for q in V+[1327])
C1=C*B1
S1=S*SB1
s1=S1-C1
assert prime(1327) and prime(1361)
assert 2*C1>S1
q=1361
# The stage-one seed conditions hold with the stated proper C gap.
assert s+sum(V)-2*A+1>=(D0+1)*V[0]
assert max(F(b,a) for a,b in zip(V,(V+[1327])[1:]))<=1+F(s-1,D0+1)
assert (s-1)*sum(F(1,q) for q in V+[1327])>=D0
# Use only the certified stage-one anchor as a bound for its true gaps.
assert s1-2*A+1>=(A+1)*q and F(s1-1,q)>=A
assert S1*(q+1)-2*C1*q>=A
print('Deficient stage one; full center anchor',A)
print('Empty-seed stage two joins at',q,'and covers its true positive excess')
