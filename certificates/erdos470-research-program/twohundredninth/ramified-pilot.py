"""First factor screen of the bounded prime-successor ramified excess-support lane."""
from math import isqrt
import sys
cap=int(sys.argv[1]) if len(sys.argv)>1 else 2000000
assert cap>=15991
s=bytearray(b'\1')*(cap+1)
s[:2]=b'\0\0'
for p in range(2,isqrt(cap)+1):
 if s[p]:s[p*p::p]=b'\0'*((cap-p*p)//p+1)
lengths=[ell for ell in range(317,7996,2) if s[ell]]
checks=0; excluded=[]; coherent=[]; pending=[]
for ell in lengths:
 out=[r for r in range(2*ell+1,cap+1,2*ell) if s[r]]
 for p in range(2*ell+1,15992,2*ell):
  if not s[p]:continue
  checks+=1
  hit=next((r for r in out if pow(p,ell,r)==1),None)
  if hit is None:
   pending.append((ell,p))
   continue
  U=(pow(p,ell)-1)//(p-1)
  assert U%ell==0 and U%(ell*ell)!=0 and U%hit==0
  U//=ell; w=0
  while U%hit==0:
   U//=hit;w+=1
  if U==1:coherent.append((ell,p,hit,w))
  else:excluded.append((ell,p,hit,w,U.bit_length()))
assert checks==574
assert checks==len(excluded)+len(coherent)+len(pending)
print('limit',cap,'pairs',checks,'excluded',len(excluded),'local coherent',len(coherent),'without factor below cap',len(pending))
for row in excluded:print('exclude',*row)
for row in coherent:print('local coherent',*row)
for row in pending:print('pending',*row)
