#!/usr/bin/env python3
from itertools import product
from math import prod,gcd,isqrt

def divs_squarefree(P):return sorted(prod(v) for v in product(*[(1,p) for p in P]))
def proper_bits(P):
 n=prod(P); ds=divs_squarefree(P);ds.remove(n);b=1
 for d in ds:b|=b<<d
 return n,ds,sum(ds),b
P=(3,5,7,89,97);C,D,s,bits=proper_bits(P);S=s+C;deficit=2*C-S
assert (C,S,s,deficit,gcd(C,S),len(D))==(906465,1693440,786975,119490,105,31)
low=[i for i in range(92) if not bits>>i&1]
assert low==[2,14,17,70,73,85,88,91]
w=s-183
assert (bits>>92)&((1<<w)-1)==(1<<w)-1
assert all((bits>>(s-i)&1)==(bits>>i&1) for i in range(92))
assert all(b-a>1 for a,b in zip(low,low[1:]))
# Exact inequalities proving d(H-d-185)>208H on the entire allowed region.
assert C-2*deficit-185>0
assert 210*(C-395)>208*C
print('seed C,sigma,s,deficiency,gcd,low gaps:',C,S,s,deficit,gcd(C,S),low)
# First escape at C implies p>393396; independently sieve all primes through 977269.
L=977269; sieve=bytearray(b'\x01')*(L+1);sieve[:2]=b'\x00\x00'
for p in range(2,isqrt(L)+1):
 if sieve[p]:
  z=p*p;sieve[z::p]=b'\x00'*(((L-z)//p)+1)
P=[p for p in range(393397,L+1) if sieve[p]]
assert len(P)==43533 and (P[0],P[-2],P[-1])==(393401,977257,977269)
num=prod(P[:-1]);den=prod(p-1 for p in P[:-1])
assert S*num<2*C*den
assert S*num*P[-1]>2*C*den*(P[-1]-1)
print('first-escape prime threshold:',P[0], 'first saturation crossing:',len(P),'last',P[-1])
# Nonvacuous finite propagation control H=315, p=11.
H=315; HD=[d for d in range(1,H) if H%d==0]; z=sum(HD);bb=1
for d in HD:bb|=bb<<d
assert [i for i in range(z+1) if not bb>>i&1]==[2,z-2]
Hp=H*11; div=[d for d in range(1,Hp) if Hp%d==0];sp=sum(div);bb2=1
for d in div:bb2|=bb2<<d
assert 2*11<=z-2*3+1
assert [i for i in range(sp+1) if not bb2>>i&1]==[2,sp-2]
assert H-z>0 and sp-Hp==558
print('propagation control H=315 to H*11=3465: gaps {2,s-2}, actual excess 558')
