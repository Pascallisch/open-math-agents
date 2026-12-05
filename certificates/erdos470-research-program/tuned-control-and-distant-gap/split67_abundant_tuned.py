"""Finite control: python split67_abundant_tuned.py (requires sympy)."""
from math import gcd, prod
from sympy import factorint, isprime, kronecker_symbol
P = [41,83,89,97,103,131,157,167,197,199,223,227,239,281,283,293,311,353,383,463,467,509,577,631,691,701,761,773,827,859,883,1009,1039,1051,1091,1151,1163,1181,1217,1223,1249,1307,1321,1373,1429,1447,1483,1487,1489,1531,1609,1627,1657,1741,1847,1867,1879,1931,1951,1987,2113,2129,113417]
assert len(P)==len(set(P))==63 and all(isprime(q) for q in P)
x=prod(P); t=67*x*x; S=prod(q*q+q+1 for q in P); sigma=68*S
factors={l for q in P for l in factorint(q*q+q+1)} | {17}
assert all(kronecker_symbol(-5159,l)==1 for l in factors)
assert gcd(t,sigma)==1 and gcd(t,1155)==1
assert 64*sigma>77*t+1
residual=64*sigma-77*t-1
assert residual%(512*7*11*17)==0
print('rank',len(P),'x modulo 8704', x%8704,'S modulo 77', S%77)
print('residual mod 5, 9, 27:',*[residual%m for m in (5,9,27)])
print('t mod 512',t%512,'sigma/t',float(sigma/t),'gcd',gcd(t,sigma))
print('output prime count',len(factors),'minimum, maximum',min(factors),max(factors))
print('residual=',residual)
