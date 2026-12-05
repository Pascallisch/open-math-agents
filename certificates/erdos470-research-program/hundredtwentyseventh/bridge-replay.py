"""Exact checks for the reordered d=4 three-base branch."""
from fractions import Fraction as F
from itertools import count

# Write the three cleared polynomials independently and compare.
for m in range(17, 401, 2):
    t = m-17
    assert m**3-20*m*m+56*m-40 == 45+243*t+31*t*t+t**3 > 0
    S = 2*m-4
    lower_p = m-2
    assert F(m*(m-3)*(m+1), m-8) <= S*(m-1)+1
    assert F(2*m+1)+F(8,m-4)<2*m+3
    extreme_pair = F(m-2,m)*F(m-2,m-3)*F(m+2,m+1)
    assert 1-extreme_pair == F(m-8,m*(m-3)*(m+1))
    for radius in (0,m-10):
        assert 9+radius <= m <= 2*m+1 <= 3*m-9-radius
        assert lower_p <= S+1

# This actual M=45 control tests the generic bridge, not the m>=17
# reordered-subclass hypotheses. The tightest preserved center is [12,21].
M,G,p,q,r,radius=45,3,13,17,23,12
old=(1,3,5,9,15,45)
S=sum(old)//G
m=M//G
d=(2*M-sum(old))//G
assert G*(d-1)+radius <= r <= G*(m-d+1)-radius
digits={0}
for item in (*old,r):
    digits|={x+item for x in digits}
assert {G*i for i in range(S+1)}<=digits
X=M*p*q
N=X*r
D=tuple(w*v for w in (1,p,q,p*q) for v in (*old,r))
assert len(D)==len(set(D)) and all(N%v==0 and v<N for v in D)
sigX=sum(old)*(p+1)*(q+1)
excess=sigX*(r+1)-2*N
assert 0 < excess < sigX
trace={0:()}
for v in D:
    trace.update({x+v:t+(v,) for x,t in list(trace.items()) if x+v<=excess and x+v not in trace})
cert=trace[excess]
assert len(cert)==len(set(cert)) and sum(cert)==excess
print("M, p, q, r, excess, certificate:", M,p,q,r,excess,cert)
