#!/usr/bin/env python3
from math import gcd
from sympy import isprime
P=[47,59,71,83,89,101,113,131,167,173,227,1553]
H=43**2; S=sum(43**i for i in range(5))
assert all(isprime(p) and p%3==2 for p in P)
for p in P:
 H*=p;S*=p*p+p+1
d=15*H*H-13*S; A=13*S-7
assert d>0 and gcd(H,S)==gcd(S,105)==1
assert 3 not in (H%3,S%3) and S%3==2
assert divmod(A,d)==(43869,254495132100598077068243075994842801505259514146576888)
print('H:',H,'sigma(H²):',S,'Δ:',d,'q quotient/remainder:',divmod(A,d))
print('relative deficiency Δ/(15H²):',float(d/(15*H*H)))
# Verify the elimination identity on the actual penultimate prefix.
p=P[-1]; H0=H//p; S0=S//(p*p+p+1)
C=15*H0**2; T=13*S0; d0=C-T; L=C*T; M=L-7*d0
D=d0*p*p-T*(p+1); N=C*p*p-7
R=d0*(M*M-7*C*T*T)
assert d0>0 and D==d and N==15*H*H-7
assert d0*N-C*D==L*p+M
assert R==L*L*D-(L*p+M)*(d0*(L*p-M)-T*L)
assert R!=0
print('final prime:',p,'Δ divides N:',N%D==0,'Δ divides elimination constant:',R%D==0)
# Director's arbitrary-b extension, checked on the same actual prefix.
b=1; W=7*d0*p+C*(T-7)
assert (p-1)*D==(d0*p-C)*p**(2*b)+T
assert (d0*p-C)*N-C*(p-1)*D==-W
assert d0*p>C
upper=((p-1)*W-T)//(d0*p-C)
assert p**(2*b)<=upper
print('arbitrary-block check: dp>C, Δ divides W:',W%D==0,'upper bound on p²:',upper)
