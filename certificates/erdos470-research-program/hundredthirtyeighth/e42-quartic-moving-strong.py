#!/usr/bin/env python3
from math import gcd
from sympy import factorint,isprime,legendre_symbol
ell=3500201
assert isprime(ell)
for q,expected in ((523,1),(5443,ell-1)):
 assert isprime(q) and q%24==19 and q%13 in (1,3,9)
 assert all(legendre_symbol(105%r,r)==1 for r in factorint(q+1) if r!=2)
 c=(-7*pow((15*q*pow(43,4,ell))%ell,-1,ell))%ell
 assert legendre_symbol(c,ell)==1 and pow(c,(ell-1)//4,ell)==expected
 print('q',q,'q+1 factors',factorint(q+1),'target',c,'quartic power',expected)
q=5443;H=43**2*47**2
S=sum(43**j for j in range(5))*sum(47**j for j in range(5))
V=q*H*H;sig=(q+1)*S; F=factorint(sig)
assert F=={2:2,11:1,31:1,1361:1,14621:1,3500201:1}
assert gcd(V,sig)==gcd(sig,105)==1 and V%13==3
assert all(legendre_symbol((-105*q)%l,l)==1 for l in F if l not in (2,13))
r=13*sig-15*V-7
assert r==-127001740943385360 and r%16==0
print('control H',H,'output factors',F,'exact residual',r)
