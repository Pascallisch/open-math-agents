#!/usr/bin/env python3
from math import gcd
A,B,U,p,a,m=5595,4796,7**4,7,4,1
S=sum(p**j for j in range(a+1));V=U//p**a
assert gcd(A,B)==gcd(U,B)==1 and B*S-A*U==m and p>m
G=gcd(A,m);h=gcd(G,S);G0=G//h
assert (B*1)%G0==0
L=(p*B-A*(p-1)*V)//G0
c=gcd(p-1,B)
assert (S//h)*L==(A//G)*V+(m//G)*p
assert gcd(L,B)==c and c*p**(2*a)<h*(A//G)*U
print('A,B,U,p,a,m',A,B,U,p,a,m,'G,h,L,c',G,h,L,c)
print('exact identity',S*L,'=',A*V+m*p,'balance',c*p**(2*a),'<',h*(A//G)*U)
# The 40005 low-endpoint control checks its exact t-budget.
A,B,p,m=13335,13312,577,41
J=B+m*(p-1);assert J==64*p and gcd(J//p,B)==gcd(p-1,B)==64
print('40005 singleton control J/p=64')
A,B,p,a,m=6725580,5764783,7,8,3
U=p**a;S=sum(p**j for j in range(a+1));V=1
G=gcd(A,m);h=gcd(G,S);G0=G//h
L=(p*B-A*(p-1))//G0;c=gcd(p-1,B)
assert gcd(A,B)==gcd(U,B)==1 and B*S-A*U==m
assert (G,h,L,c)==(3,3,1,1)
assert (S//h)*L==(A//G)*V+(m//G)*p
assert c*p**(2*a)<h*(A//G)*U
print('arbitrary-gcd control A,B,U,p,a,m',A,B,U,p,a,m,'G,h,L,c',G,h,L,c)
