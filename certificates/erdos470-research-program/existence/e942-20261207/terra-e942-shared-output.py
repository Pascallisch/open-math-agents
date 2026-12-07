"""Shared-output necessary conditions and a selected exact-prefix exclusion."""
from math import prod,isqrt,gcd

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
# Planted positive-shift control: changed coefficients, not E942.
A,C,r,s=84,95,11,23
k=(s+1)//(r+1);d=C-A
assert k==2 and (s+1)==k*(r+1)
assert A*(r+1)*(s+1)-C*r*s==157
assert k*(r+1)*(d*r-A)==C*r-157
assert (C+157)%(r+1)==0 and d*r<3*A
G=317**4*631;sg=sum(317**i for i in range(5))*632
P=(1423,1447,1453,1471,1531,1543);x=1319
assert all(prime(p) for p in (317,631,*P,x))
V=G*prod(P)*x*x;A=104*sg*prod(p+1 for p in P)*(x*x+x+1);C=105*V;d=C-A
big=85221620652477540735679734830485444081
assert d>0 and C+157==2*71*big
assert prime(71) and big>485780 and 3*A<485779*d
print('planted exact control: A=84 C=95 r=11 s=23 k=2')
print('selected E942 prefix V:',V,'A:',A,'C:',C,'d:',d)
print('C+157 = 2 * 71 *',big)
print('r<485779, so r+1 cannot be an even divisor >142')
print('large factor primality requires separate matched ECPP replay')
