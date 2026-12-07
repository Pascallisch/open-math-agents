#!/usr/bin/env python3
"""Thing 2: least reserve cardinality per actual row split."""
import itertools,sys
from collections import Counter
exec(open('ae-t9-exact.py').read().split('Nsets=')[0])

def lengths(D,E):
 R={0:0}
 for d in D:
  for s,k in tuple(R.items()):
   if s+d<=E and (s+d not in R or R[s+d]>k+1):R[s+d]=k+1
 return R
counts=Counter(); first={}
for ln in sys.stdin:
 N,E,K,p,q,r,mass=map(int,ln.split())
 D=divs(K);U=lengths(D,E);z=sorted(U)
 B0=0
 for j in U:B0|=1<<j
 cap=(1<<(E+1))-1
 best=len(D)+1
 for x,y in itertools.combinations([p,q,r],2):
  f=x+y; P=0
  for b in z[1:]:
   if f*b>E: break
   P|=(B0<<(f*b))&cap
  R=P.to_bytes((E+8)//8,'little')
  for h in [p*q,p*r,q*r]:
   for k in z[1:]:
    rem=E-h*k
    if rem<f:break
    if U[k]<best and (R[rem//8]>>(rem%8))&1:
     b=next(b for b in z[1:] if rem-f*b in U)
     best=U[k]; cert=(x,y,h,b,k,rem-f*b)
  if best==1:break
 assert best<=len(D)
 counts[best]+=1
 if best not in first:
  first[best]=(N,E,K,p,q,r,mass,cert)
  print('first',best,*first[best],flush=True)
print('minimum single mixed row physical divisor count',sorted(counts.items()))
