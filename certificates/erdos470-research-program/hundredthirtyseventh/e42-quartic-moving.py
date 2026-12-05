#!/usr/bin/env python3
from math import gcd
from sympy import factorint,isprime,legendre_symbol
l=3500201
assert isprime(l) and factorint(l-1)=={2:3,5:2,11:1,37:1,43:1}
assert sum(43**i for i in range(5))==l
for q in (103,757):
 assert isprime(q) and q%3==1 and legendre_symbol(q%13,13)==1
 assert all(legendre_symbol(105%r,r)==1 for r in factorint(q+1) if r!=2)
 c=(-7*pow((15*q*pow(43,4,l))%l,-1,l))%l
 assert legendre_symbol(c,l)==1
 print('q:',q,'quartic target:',c,'power:',pow(c,(l-1)//4,l))
 assert pow(c,(l-1)//4,l)==(1 if q==103 else l-1)
q=757;H=43**2*83**2*509**2
S=1
for p in (43,83,509):S*=sum(p**i for i in range(5))
V=q*H*H; sig=(q+1)*S; f=factorint(sig)
assert f=={2:1,11:1,379:1,3500201:1,48037081:1,6114099671:1}
assert gcd(V,sig)==gcd(sig,105)==1 and V%13==3
assert all(legendre_symbol((-105*q)%r,r)==1 for r in f if r not in (2,13))
R=13*sig-15*V-7
assert R==-12232993555911452239984918668
print('control H:',H,'sigma factors:',f,'exact residual:',R)
