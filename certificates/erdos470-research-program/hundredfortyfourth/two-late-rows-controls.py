#!/usr/bin/env python3
from math import gcd,isqrt
from sympy import divisors,isprime,legendre_symbol
cases=[
 (315,3,306,630,313,317,[]),
 (495,23,418,954,457,461,[1,9,11,15]),
 (525,18,449,994,467,479,[5,7,15,21]),
 (2025,23,1703,3753,1721,1733,[1,3,15,25,45,75,135]),
]
for C,F,U,n,q,r,rep in cases:
 ds=divisors(C); S=sum(ds);W=U-F+1; Y=1
 for d in ds:Y|=Y<<d
 assert S<2*C and F<=U and all((Y>>i)&1 for i in range(F,U+1))
 assert isprime(q) and isprime(r) and q!=r and gcd(C,q*r)==1 and min(q,r)>W
 assert n>2*U-F+1 and n<=3*W+2
 assert all(t<0 or not ((Y>>t)&1) for t in (n,n-q,n-r))
 assert len(rep)==len(set(rep)) and set(rep)<=set(ds) and sum(rep)==n-q-r
 assert (Y>>(n-q-r))&1
 assert n%gcd(C,S)==0 and (n%2==0 or isqrt(C)**2==C)
 assert S*q*r < 2*C*(q-1)*(r-1)
 print('C,S,F,U,W,n,q,r,old representation:',C,S,F,U,W,n,q,r,rep)
assert legendre_symbol((-2*3753)%11,11)==-1
assert legendre_symbol((-2*3753)%31,31)==-1
print('odd target fails exact output characters at 11 and 31')
