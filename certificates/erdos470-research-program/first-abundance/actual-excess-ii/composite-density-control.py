#!/usr/bin/env python3
"""Exact bounded composite-row control, not an actual first-abundance search."""
from fractions import Fraction
from itertools import product

primes=(47,53,59)
R=1
for p in primes: R*=p
rd=[1]
for p in primes: rd += [p*d for d in rd]
coins=[d*e for d,e in product((1,3,5,9,15,25,45,75,225),rd)]
assert len(coins)==len(set(coins))==72
x,y=14*R,23*R
bits=1
mask=(1<<(y+1))-1
for coin in coins: bits=(bits | (bits<<coin)) & mask
width=y-x+1
assert (bits>>x) & ((1<<width)-1) == (1<<width)-1
assert y-x>=156
assert 156*158*x+x+156 < 156*15*157*R
assert 158*y>22*157*R
q=109
K=225*R**2*157**2*q**2
sig=403
for p in (*primes,157,q): sig*=p*p+p+1
D=2*K-sig
assert D>0 and K%D != 0 and D%(225*q)!=0
print('R',R,'physical divisor coins',len(coins),'bank interval',x,y)
print('K',K,'actual D',D,'index',Fraction(sig,K))
print('D divides K:', K%D==0, 'D mod 225q:', D%(225*q))
