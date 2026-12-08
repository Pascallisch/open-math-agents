#!/usr/bin/env python3
from math import gcd,prod
fixed=((3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1))
x=88494327859513
V=prod(p**e for p,e in fixed);S=prod(sum(p**j for j in range(e+1)) for p,e in fixed)
for b in (1,4,6,9,10,12,13):
 H=V*x**b;s=S*sum(x**j for j in range(b+1));d=2*H-s
 assert d>6 and gcd(d,s*(s+6))==6 and (s+6)%d!=0
 print('b:',b,'gcd(d,s(s+6)):',6,'F=6 impossible: yes')
# Literal planted control H=5, p=3, a=2, r=7.
H,s,d,p,a,r=5,6,4,3,2,7
E=d*p**a-s*sum(p**j for j in range(a))
F=d*r-s;G=s*(r+1);t=G-F*(p-1);N0=s*(s+d+6)+6*d
K=d*N0**a-s*sum(N0**j*(6*d)**(a-j) for j in range(a))
assert E==12 and t==4 and t*E==N0-6*d*p and K%E==0
# Prime-support lemma plus E|K gives the valuation bound, not prime support alone.
bad=K
while (g:=gcd(bad,6*gcd(d,s*(s+6))))>1:bad//=g
Kbad=K//bad
Egood=E
while (g:=gcd(Egood,6*gcd(d,s*(s+6))))>1:Egood//=g
assert Egood>=E//Kbad and Egood*Kbad>=E
print('literal control E,t,N0,K,Kbad,Egood:',E,t,N0,K,Kbad,Egood)

# P29 physical control 1155=3·5·7·11.
H,s,d,p,r,q=3,4,2,5,7,11
assert 2*H*p*r*q-s*(p+1)*(r+1)*(q+1)==6
u=d*p-s;v=d*r-s;W=d*p*r-s*(p+r+1)
Kp=2*H*s*p*(p+1)+6*u
Psi=4*H*H*s*s*r*(r+1)+12*H*s*v
assert (u,v,W,Kp,Psi)==(6,10,18,756,33696)
assert u*v==2*H*s+d*W and q*W==s*(p+1)*(r+1)+6
assert Kp%W==Psi%W==0
print('P29 actual 1155: W,Kp,Psi=',W,Kp,Psi,'quotients:',Kp//W,Psi//W)
