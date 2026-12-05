#!/usr/bin/env python3
from math import gcd,isqrt,prod
from sympy import isprime
P=[47,59,71,83,89,101,113,131,167,173,197,227,239,251,257,269,311]
assert all(isprime(p) and p>42 and p%3==2 for p in P)
H=prod(P); T=H*H; sig=prod(p*p+p+1 for p in P)
assert gcd(T,sig)==gcd(sig,105)==1 and sig%3==1
S=13*sig; d=15*T-S
assert d>0
lo=S//d+1
hi=(S+isqrt(S*S+d*(S-7)))//d
while d*hi*hi-2*S*hi-S+7>=0:hi-=1
while d*(hi+1)**2-2*S*(hi+1)-S+7<0:hi+=1
assert (lo,hi)==(12470,24938)
hits=[]
for q in range(lo,hi+1):
 num=S*(q+1)-7; den=d*q-S
 assert den>0
 r,rem=divmod(num,den)
 if rem==0:hits.append((q,r))
assert not hits
print('H:',H,'d:',d,'S:',S)
print('relative deficiency:',float(d/(15*T)))
print('integer q range:',lo,hi,'count:',hi-lo+1,'integer r hits:',len(hits))
