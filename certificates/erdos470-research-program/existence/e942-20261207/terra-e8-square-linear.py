#!/usr/bin/env python3
from fractions import Fraction
from math import gcd,isqrt,prod

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def sig(n):return sum(d+(n//d if d*d<n else 0) for d in range(1,isqrt(n)+1) if n%d==0)
ps=(5,11,13,17,19,23,29,31,37,41)
assert all(prime(p) and gcd(p,21)==1 for p in ps)
U=Fraction(1); zmin=1
for k,p in enumerate(ps,1):
 U*=Fraction(p,p-1); zmin*=p
 floor=Fraction(2*zmin*zmin-zmin-2,zmin*zmin)
 assert U<floor
 print('rank',k,'z_min',zmin,'saturation gap',floor-U)
ps_plus=[]
n=11
while len(ps_plus)<26:
 if prime(n) and gcd(n,105)==1:ps_plus.append(n)
 n+=1
assert ps_plus[-1]==113
U=Fraction(1); zmin=1
for k,p in enumerate(ps_plus,1):
 U*=Fraction(p,p-1); zmin*=p
 assert U<Fraction(2*zmin*zmin-zmin-2,zmin*zmin)
print('epsilon +1: all 26 rank-specific exact saturation checks pass; last prime',ps_plus[-1])
for eps,z in ((1,11),(1,17),(1,23),(-1,5),(-1,17),(-1,29)):
 t=2*z-4*eps-1; H=z*z;S=sig(H);N=H*t;actual=S*(t+1)-2*N
 assert z%2 and t>7 and prime(t) and gcd(z,t)==1 and gcd(21,N)==1
 required=2*H-z-2*eps
 assert actual!=8 and actual==8+(S-required)*(t+1)
 print('eps,z,t,sigma(H),required,actual E:',eps,z,t,S,required,actual)
