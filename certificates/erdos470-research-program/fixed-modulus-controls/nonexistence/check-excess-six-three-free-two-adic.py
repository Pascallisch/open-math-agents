#!/usr/bin/env python3
from math import gcd,isqrt

def prime(n):return n>=2 and all(n%j for j in range(2,isqrt(n)+1))
table={(3,1):1,(3,5):3,(11,1):3,(11,5):1}
for p in range(3,200,8):
 for a in range(1,32,4):
  z=sum(pow(p,j,16) for j in range(a+1))%16
  assert z%4==0 and z//4==table[(p%16,a%8)]
print('unique-odd-block mod-16 table:',table)
B=19*29**2;S=20*(29**2+29+1);E=S-2*B
assert (B,S,E)==(15979,17420,-14538) and E%144==6 and S<2*B and gcd(B,S)==1 and gcd(B,15)==1
print('deficient seed:',B,S,E,'E mod 144',E%144)
for m,q in [(1,761),(2,1217),(3,1901),(4,12161)]:
 assert prime(q) and q%4==1 and q%19==1
 L=16*3**m; BB=19*q*q;SS=20*(q*q+q+1)
 assert (SS-2*BB)%L==6 and SS<2*BB and gcd(BB,SS)==1 and gcd(BB,15)==1
 print('seed precision m, q, modulus:',m,q,L)
print('All checks passed; large-rank semiperfect controls depend on the cited extension theorem.')
