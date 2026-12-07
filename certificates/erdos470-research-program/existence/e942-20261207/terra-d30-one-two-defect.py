#!/usr/bin/env python3
from math import gcd,isqrt
F={3:2,5:1,7:1,109:1,2297:1,584203:2}
def prime(n):return n>1 and all(n%i for i in range(2,isqrt(n)+1))
def val(f):
 n=1
 for p,a in f.items():n*=p**a
 return n
def sig(f):
 n=1
 for p,a in f.items():n*=sum(p**i for i in range(a+1))
 return n
assert all(prime(p) for p in F)
P=34335;S=68640;d=30;T=2289;q=2297;r=584203;k=q-T
assert val({3:2,5:1,7:1,109:1})==P and sig({3:2,5:1,7:1,109:1})==S==2*P-d
A=(T-1)*(q+1);h=(k+1)*r-A
assert k==8 and h==3 and h%2==1 and 1<=h<k
assert (A+h)%(k+1)==0 and h*(A+h)<(k+1)*A
assert 2*r-q>P-d-1907 and 2*r>P and 13*q<P
N=val(F); SN=sig(F);E=SN-2*N
assert (N,SN,E)==(26916935423305081455,53833870846715319360,105156450)
ex={3:-1380355662701238090,5:-1794462361536146022,7:-961319122247751210,109:-4489897484165814,2297:-10198694593710,584203:-90}
for p in F:
 f=F.copy();f[p]-=1
 assert sig(f)-2*val(f)==ex[p]<0
print('P,S,T,q,r,k,h:',P,S,T,q,r,k,h)
print('N,sigma(N),actual excess:',N,SN,E)
print('prime-deletion excesses:',ex)
print('gcd(N,sigma(N)):',gcd(N,SN))
print('all exact checks pass')
