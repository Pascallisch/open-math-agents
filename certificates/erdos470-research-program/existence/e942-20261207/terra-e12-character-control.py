"""Exact algebra and local controls for E12 cross-output restrictions."""
from math import isqrt,prod
# Algebraic identities for selected p values; no sigma equality claimed.
for p in (17,29,281):
 H=p*p-5*p+1;K=p*p-6*p+6
 assert (p-4)**2+2*H==3*K
 assert (p*p+p+1)*2*K-2*p*p*H==12
# q=73 meets the earlier q=1 mod24 condition but fails the new character.
q=73;ell=(q+1)//2
assert ell==37 and all(ell%d for d in range(2,isqrt(ell)+1))
assert q%24==1 and q%16==9
assert pow(3,(ell-1)//2,ell)==1
assert pow(q,(ell-1)//2,ell)==1
assert pow(ell-2,(ell-1)//2,ell)==ell-1
# Stronger minimal product: 175 even blocks and one odd block.
limit=2411;sv=bytearray(b'\x01')*(limit+1);sv[0]=sv[1]=0
for p in range(2,isqrt(limit)+1):
 if sv[p]:sv[p*p:limit+1:p]=b'\0'*((limit-p*p)//p+1)
P=[p for p in range(5,limit+1,2) if sv[p] and p!=7 and pow(21,(p-1)//2,p)==1]
assert len(P)==176 and P[-1]==2411
Hmin=prod(P[:-1])**2*P[-1]
assert Hmin>=10**1017 and Hmin<10**1018
print('q=73: (3/37)=1, (73/37)=1, (-2/37)=-1')
print('175 squared split primes times 2411: 1018 digits')
print('p²>H implies p>10^508: at least 509 digits')
