#!/usr/bin/env python3
"""Verify necessary square-core frontier via four-way even-exponent boxes."""
from math import gcd, prod
P=(3,5,7,11,13,17,19,23,29,31)
P0=524309
# y_floor exponent vector and status: True permits all larger even exponents.

def inside(es,active):
 for i in (1,2,5,6):
  if es[i]!=0 or active[i]:return False
 if es[3]!=4 or active[3]:return False
 return all(es[i]>=lo for i,lo in ((0,12),(4,6),(7,4),(8,4),(9,4)))

def run(E, fanout=4):
 stack=[((0,)*10,(True,)*10)]
 nodes=0;found=[];counts=[0,0,0,0]
 while stack:
  es,on=stack.pop(); nodes+=1
  xs=[p**e for p,e in zip(P,es)]; y=prod(xs)
  sigmas=[(p*x-1)//(p-1) for p,x in zip(P,xs)]
  s=prod(sigmas)
  if s>=2*y:counts[0]+=1;continue
  # I(y) must be > 2 (1-1/P0)^2.
  un,ud=s,y
  for p,x,a in zip(P,xs,on):
   if a:un*=p*x;ud*=p*x-1
  if un*P0*P0<=2*(P0-1)**2*ud:counts[1]+=1;continue
  mask=1
  for d in range(1,E+1,2):
   if y%d==0:mask|=mask<<d
  if mask>>E&1:counts[2]+=1;continue
  sigfixed=prod(sigma for sigma,a in zip(sigmas,on) if not a)
  if E%gcd(y,sigfixed):counts[3]+=1;continue
  if inside(es,on):found.append((es,on));continue
  ids=[i for i,a in enumerate(on) if a]
  if not ids:
   return nodes,counts,found,('OUTSIDE',es)
  i=min(ids,key=lambda i:P[i]*xs[i])
  for k in range(fanout):
   en=list(es);en[i]+=2*k
   an=list(on);an[i]=(k==fanout-1)
   stack.append((tuple(en),tuple(an)))
 return nodes,counts,found,None

if __name__=='__main__':
 for E in (6,18):
  out=run(E)
  print('E',E,'nodes',out[0],'pruned',out[1],'inside boxes',len(out[2]),'outside',out[3],flush=True)
  for b in out[2]:print('box',b)
  assert out[3] is None and out[2]
