#!/usr/bin/env python3
from math import isqrt
def prime(p):return p>1 and all(p%j for j in range(2,isqrt(p)+1))
p,q,D,r,l=8573,220454687,3,167,83
assert all(prime(x) for x in (p,q,r,l)) and r==2*l+1
assert q==D*p*p-(D+1)*p+1-D*D and p>=2*D*(D+1)
B=D*p-1;A=B-D;h=B//2
assert B%2==0 and h==7*11*r and h%(r*r)!=0
P=p**3;R=q*q;sP=P+p*p+p+1;sR=R+q+1
C=A*sP*sR-B*P*R
assert 0<C<min(A*sP,A*sR)
cap=(B*P*R+C-1)//C
assert 3**(l-1)>cap
print(p,q,h,r,l,C,cap)
