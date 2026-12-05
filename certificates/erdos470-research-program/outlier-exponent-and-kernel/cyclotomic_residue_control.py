#!/usr/bin/env python3
from math import isqrt,prod

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def phi_v_mod(u,v,L):
 s=0;z=1
 for _ in range(v):s=(s+z)%L;z=z*u%L
 return s

def allowed(u,v):
 if u==1:return v%7 in (1,2,4)
 if u in (2,4):return v%3==1
 if u in (3,5):return v!=3
 return True

# Exact v=3 table: 0 means forbidden 7 output; -1 inert Jacobi sign.
T=[]
for u in range(1,7):
 z=phi_v_mod(u,3,7);ch=0 if z==0 else (1 if pow(z,3,7)==1 else -1)
 T.append((u,z,ch))
assert T==[(1,3,-1),(2,0,0),(3,6,-1),(4,0,0),(5,3,-1),(6,1,1)]
print('v=3 table (u,Phi3 mod7,character):',T)
# Unit orders modulo 7 and all odd prime residue possibilities up to 1000.
orders={}
for u in range(1,7):
 orders[u]=next(k for k in range(1,7) if pow(u,k,7)==1)
assert orders=={1:1,2:3,3:6,4:3,5:6,6:2}
for u in range(1,7):
 for v in range(3,1001,2):
  if not prime(v):continue
  z=phi_v_mod(u,v,7)
  actual=(z!=0 and pow(z,3,7)==1)
  assert actual==allowed(u,v),(u,v,z)
print('orders:',orders,'odd-prime residue checks passed')
K=67;D=-77*K
# q=232891 lies in the supplier class and has an explicit inert output 13.
q=232891;M=q*q+q+1
assert prime(q) and (q%3,q%5,q%4,q%7,q%11,q%K)==(1,1,3,1,10,66)
assert M%13==0 and pow(D%13,6,13)==12
print('negative control q, inert output:',q,13)
# q=8192491 is in u=6 class and all Phi3 outputs split; not an E6 solution.
q=8192491;F=(3,1579,4057,3492397);M=q*q+q+1
assert prime(q) and (q%3,q%5,q%4,q%7,q%11,q%K)==(1,1,3,6,10,66)
assert all(prime(r) and pow(D%r,(r-1)//2,r)==1 for r in F)
assert prod(F)==M
print('positive local control q,Phi3 factors:',q,F)
