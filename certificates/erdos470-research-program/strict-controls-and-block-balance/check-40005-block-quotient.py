#!/usr/bin/env python3
from math import gcd
A=13335;B=13312;X=40005;p=577
for a,expected_m in [(1,41),(2,36969)]:
 U=p**a;S=sum(p**i for i in range(a+1));m=B*S-A*U
 J=B+m*(p-1);assert m==expected_m and J%U==0
 t=J//U
 assert t==64 and gcd(t,B)==gcd(p-1,B)==64
 print('a',a,'m',m,'E',6*m,'tail quotient',t)
N=X*p**2
assert 11*p**4>2*N and 6*36969>p
print('squared control violates bound when E<p is removed; N',N)
