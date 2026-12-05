#!/usr/bin/env python3
from fractions import Fraction
from math import prod,gcd,isqrt

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def sigma(F):return prod(sum(p**j for j in range(e+1)) for p,e in F)
C=3*7*11;CF=[(3,1),(7,1),(11,1)];S=sigma(CF)
assert C==231 and S==384 and gcd(2*C,S)==6 and 2*C-S==78
D=[1,3,7,11,21,33,77,231];bits=1
for x in D:bits|=bits<<x
assert not bits>>6&1
# Exact upper comparison for any one-base square x² with a fresh odd r.
R=Fraction(64)*Fraction(13,12)/(77-Fraction(64)*Fraction(13,12))
assert R==Fraction(208,23) and R<10
# Formal inversion at x=13 and actual locally compatible r=67.
x=13;r=67;A=x*x;T=sigma([(x,2)]);delta=77*A-64*T
assert prime(x) and prime(r) and (A,T,delta)==(169,183,1301)
assert divmod(64*T-1,delta)==(9,2)
t=r*A;St=(r+1)*T;N=C*t;SN=S*St
assert (t,St)==(11323,12444) and t%64==59 and gcd(t,St)==1
assert gcd(t,1155)==1 and N==2615613 and SN==4778496
assert 64*St-77*t==-75455 and SN-2*N==6*(-75455)
print('C,sigma,deficiency,gcd(2C,sigma),6 missing:',C,S,2*C-S,gcd(2*C,S),True)
print('one-base inversion bound:',R,'x=13 formal quotient',divmod(64*T-1,delta))
print('actual r,x,t,sigma(t),N,excess:',r,x,t,St,N,SN-2*N)
