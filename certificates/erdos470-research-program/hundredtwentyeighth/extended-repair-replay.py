"""Exact reconstruction with extended digits, and endpoint arithmetic controls."""
from fractions import Fraction as F
from itertools import product
from math import prod

M = 1155
core = (3,5,7,11)
m = M//3
radius = 3
p,q,r = 1009,1013,1601
old = sorted(prod(t) for t in product(*[(1,u) for u in core]))
old_sum = sum(old)
S = old_sum//3
N = M*p*q*r
assert N == 1890052761135
E = old_sum*(p+1)*(q+1)*(r+1)-2*N
assert E == 3410850
assert S+1 < p and 3+radius <= q <= 3*m-3-radius
T = S+(q-radius)//3
assert p <= T+1 and r <= T*(p+1)+1
assert old_sum*(p+1)*(r+1) < 2*M*p*r
weights=[1,p,r,p*r]
spans=[0]
for w in weights:
    assert w <= spans[-1]+1
    spans.append(spans[-1]+T*w)
one={0:()}
for c in old+[q]:
    one.update({n+c:s+(c,) for n,s in list(one.items()) if n+c not in one})
assert all(3*x in one for x in range(T+1))
left=E//3
certificate=[]
for w,L in reversed(list(zip(weights,spans))):
    digit=max(0, (left-L+w-1)//w)
    left -= w*digit
    assert 0 <= digit <= T and 0 <= left <= L
    certificate.extend(w*d for d in one[3*digit])
assert E%3==0 and left==0
assert len(certificate)==len(set(certificate))
assert all(N%d==0 and d<N for d in certificate)
assert sum(certificate)==E
print("real control M,p,q,r,N,E,S,T:", M,p,q,r,N,E,S,T)
print("independent repaired-row certificate:", sorted(certificate))
for m in range(9,401,2):
    S=2*m-2
    a0,b0=2*m-1,2*m+1
    rat=F(m-1,m)*F(a0,a0-1)*F(b0,b0-1)
    assert 1-rat == F(1,4*m*m)
    for p in (m+2,2*m-3):
        assert F(2*(m-1)**2,m*(p-1))>1
    for d in range(1,m,2):
        S=2*m-d
        for radius in (0,1,(m-d)//2):
            z=3*(m-d+1)-radius
            if z>=3*(d-1)+radius:
                assert 2*z+radius <= 3*S+3
                assert S+(z-radius)//3+1>=z
print("independent exact endpoint arithmetic: PASS")
