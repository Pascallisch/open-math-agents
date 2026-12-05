#!/usr/bin/env python3
from math import gcd,isqrt,prod

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
# U=31^8 * 41^2: lambda=3, u=2 and 1.
p3=31**2+31+1;p9=31**6+31**3+1;q3=41**2+41+1
assert (p3,p9,q3)==(993,887533473,1723)
assert p3==3*331 and p9==3*3637*81343 and all(prime(x) for x in (3,331,3637,81343,1723))
S=p3*p9*q3; U=31**8*41**2
P1=331*3637*81343*1723;P2=3637*81343
assert S==9*P1 and all(x%3==1 for x in (331,3637,81343,1723))
assert all(x%9==1 for x in (3637,81343))
assert 9*P1>U and 3*P2>31**6
print('U',U,'sigma(U)',S,'P1',P1,'P2',P2)
print('strict scaled margins j=1,2:',9*P1-U,3*P2-31**6)
# Two label families; the same output prime 31 occurs in both.
Q3=(67**2+67+1)//3;Q5=sum(47**j for j in range(5))
assert Q3==7**2*31==1519 and Q5==11*31*14621==4985761
assert all(prime(x) for x in (7,11,31,14621)) and gcd(Q3,Q5)==31
S2=3*Q3*Q5; J=S2//31
assert J%Q3==J%Q5==0 and J%(Q3*Q5)!=0
print('Q3',Q3,'Q5',Q5,'product',Q3*Q5,'sigma',S2,'separator J',J)
# Composite odd label d=21, p=23, with the unique possible exceptional output 7.
p=23
phi=p**12-p**11+p**9-p**8+p**6-p**4+p**3-p+1
factors=(7,43,170689,408030421)
assert all(prime(x) for x in factors) and phi==prod(factors)
assert pow(p,3,7)==1 and p%7!=1
assert all(x%21==1 for x in factors if x!=7)
assert phi> (p-1)**12
print('Phi_21(23)',phi,'factors',factors,'stripped',phi//7)
