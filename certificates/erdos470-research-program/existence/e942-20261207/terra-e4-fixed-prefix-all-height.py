#!/usr/bin/env python3
from math import gcd
G,A,d,p=25,31,19,7
assert gcd(G,p)==1 and d==2*G-A
for a in (1,2,3):
 x=p**(2*a); F=sum(p**i for i in range(2*a))
 D=d*x-A*F;L=A*G*F-2*d;c=d*(p-1)-A;M=2*d*(p-1)+A*(G-2)
 assert D>0 and L>0 and c!=0 and M>0
 assert d*(G*x-2)-G*D==L
 assert c*(G*x-2)-G*(p-1)*D==-M
 assert (p-1)*D==c*x+A
 print('a,D,L,c,M, D|(H−2):',a,D,L,c,M,(G*x-2)%D==0)
# Nonsquare odd G: the forced divisor is D/2, not D.
G,A,d,p,k=15,24,6,7,2
H=G*p*p;D=d*p*p-A*(p+1);e=D//gcd(D,2)
R=d*((A*G-k*d)**2-k*A*A*G)
assert (H,D,e,R)==(735,102,51,622944)
a0=A*G; b0=a0-k*d; L=a0*p+b0
assert d*(H-k)-G*D==L
assert a0*a0*D-(d*a0*p-d*b0-A*a0)*L==R
assert e%2==1 and (H-k)%2==1
print('nonsquare control H,D,e,R, (H−k)%e,R%e:',H,D,e,R,(H-k)%e,R%e)
