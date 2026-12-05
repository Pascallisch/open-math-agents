#!/usr/bin/env python3
from math import gcd,isqrt
X=40005;S=79872;A=13335;B=13312;r=4667251;E=2*X*23
assert all(r%d for d in range(2,isqrt(r)+1))
assert r>E and r%A==1 and r%23==22
assert (2*X-S,S//6,2*X//6)==(138,B,A)
# σ(r^(A−1)) mod 2X, without constructing the huge integer.
mod=2*X
sigW=((pow(r,A,mod*(r-1))-1)//(r-1))%mod
assert (S*sigW)%mod==0 and S%r and gcd(2*X,S)==6
# σ(W)=1 mod r, so the fresh base contributes nothing to the gcd.
assert r>2*X//(2*X-S) and pow(r,A-1,23)==1
sigW23=sum(pow(r,j,23) for j in range(A))%23
Bprime=(B*sigW23*pow(A,-1,23))%23
assert sigW23==1 and Bprime==1 and E//(2*X)==23
assert A%21==0 and pow(r,3,43)!=1 and pow(r,7,43)!=1 and pow(r,21,43)==1
assert pow(-23,21,43)==42
print('prime r',r,'E',E,'h_new',2*X,'A_new is a square, m_new',23)
print('new A,B mod23',1,Bprime,'but inert output 43 has order',21)
