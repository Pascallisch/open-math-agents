#!/usr/bin/env python3
from math import gcd
from sympy import isprime,factorint,legendre_symbol
ell=3500201
assert isprime(ell) and gcd(12,ell-1)==4
for q,expected in ((134923,1),(189523,ell-1)):
 assert isprime(q) and q%2184==1699
 assert all(legendre_symbol(105%p,p)==1 for p in factorint(q+1) if p!=2)
 c=(-7*pow(15*q*pow(43,4,ell),-1,ell))%ell
 assert legendre_symbol(c,ell)==1 and pow(c,(ell-1)//4,ell)==expected
 print('q',q,'q+1',factorint(q+1),'c',c,'12th-power test',expected)
q=189523;p=149;assert isprime(p) and p%7!=1
H=43**2*p**6
S=sum(43**i for i in range(5))*sum(p**i for i in range(13))
V=q*H*H;sig=(q+1)*S
F=factorint(sig)
assert F=={2:2,47381:1,3500201:1,120547934639675608922684101:1}
assert gcd(V,sig)==gcd(sig,105)==1 and V%13==3
assert all(legendre_symbol((-105*q)%l,l)==1 for l in F if l not in (2,13))
r=13*sig-15*V-7
assert r==-124171014921416325379835661637117627440 and r%16==0
print('control H',H,'sigma factors',F,'exact residual',r)
