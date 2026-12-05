#!/usr/bin/env python3
"""Disjoint odd-smooth exponent boxes, independent representation and four-way split."""
from math import prod,gcd
from collections import Counter
P=(3,5,7,11,13,17,19,23,29,31); Q=524309

def cover(E,fanout=4):
 stack=[((0,)*10,(True,)*10)]
 vis=0; hit=[];pruned=[0]*4
 while stack:
  es,on=stack.pop();vis+=1
  xs=[p**e for p,e in zip(P,es)]
  n=prod(xs)
  sigs=[(p*x-1)//(p-1) for p,x in zip(P,xs)]
  sig=prod(sigs)
  if sig>=2*n:pruned[0]+=1;continue
  un,ud=sig,n
  for p,x,a in zip(P,xs,on):
   if a:un*=p*x;ud*=p*x-1
  if un*Q*Q<=2*(Q-1)**2*ud:pruned[1]+=1;continue
  mask=1
  for d in range(1,E+1,2):
   if n%d==0:mask|=mask<<d
  if mask>>E&1:pruned[2]+=1;continue
  sigfix=prod(s for s,a in zip(sigs,on) if not a)
  if E%gcd(n,sigfix):pruned[3]+=1;continue
  # All remaining exponents preserve support and index remains in permitted interval.
  if sig*Q*Q>2*(Q-1)**2*n and un<2*ud and all(not a or e>0 for e,a in zip(es,on)):
   hit.append((es,on));continue
  ids=[i for i,a in enumerate(on) if a]
  if not ids:raise AssertionError((E,es))
  i=min(ids,key=lambda i:P[i]*xs[i])
  for k in range(fanout):
   ex=list(es);ex[i]+=k
   state=list(on);state[i]=k==fanout-1
   stack.append((tuple(ex),tuple(state)))
 return vis,pruned,hit

if __name__=='__main__':
 union=set()
 for E in (6,10,18):
  vis,pruned,hit=cover(E)
  sup=Counter(tuple(p for p,e in zip(P,es) if e>0) for es,on in hit)
  union.update(sup)
  print('E',E,'boxes',vis,'survivor boxes',len(hit),'support count',len(sup),'prunes',pruned,flush=True)
  print('supports',sorted(sup))
  for es,on in hit:
   if sum(e>0 for e in es)==4:print('four support',es,on)
 print('union support count',len(union))
