#!/usr/bin/env python3
"""Independently reconstruct wheel residues with direct CRT and check receipt coverage."""
from math import prod
from pathlib import Path
from collections import Counter
import itertools,json
P=Path
def plan(kind):
 lines=iter(P(f'ae-t22-quartic-{kind}-plan.txt').read_text().splitlines())
 for name in ('trap','square'):
  row=next(lines).split()
  assert row[0]==name and len(row)==11
  A,B,d,K,T,y,split,R,cap,n=map(int,row[1:])
  assert d==B-A and K==B*(A-157) and T==157*d and y==A//d+2
  x=lambda r:d*r**4-A*(r**3+r*r+r+1)
  w=lambda r:K+T*r
  assert y<split<=R and 0<x(y)<=w(y) and x(R)<=w(R) and x(R+1)>w(R+1)
  assert w(split)//x(split)==cap
  assert w(split)*x(split+1)-w(split+1)*x(split) < x(split)*x(split+1)
  assert w(split-1)*x(split)-w(split)*x(split-1) >= x(split-1)*x(split)
  if kind=='direct':
   gap=split-y; b=gap.bit_length(); e=w(y+2**b).bit_length()-124
   z=[x(y),4*d*y**3-A*(3*y*y+2*y+1),6*d*y*y-A*(3*y+1),4*d*y-A,d]
   assert all(c>0 for c in z) and x(y+2**b)<=w(y+2**b) and e>=0
   a=[(c<<j*b)>>e for j,c in enumerate(z)]; u=w(y)>>e; v=(T<<b)>>e
   assert all(c.bit_length()<=124 for c in a+[u,v])
   for t in [0,1,gap-1]+[gap*i//4096 for i in range(4096)]:
    X=a[-1]
    for q in reversed(a[:-1]):
     true=X*t>>b
     splitprod=((X>>64)*t<<(64-b))+(((X%(1<<64))*t)>>b)
     assert true==splitprod and true.bit_length()<=124
     X=true+q
    W=u+(v*t>>b)
    xx=x(y+t);ww=w(y+t)
    assert X<<e<=xx<(X+9)<<e and W<<e<=ww<(W+3)<<e
    if X>0:
     q=W//X
     fast=q*(X+9)>=W or (q+1)*X<=W+3
     slow=-(-W//(X+9))<=(W+3)//X
     assert fast==slow and (ww%xx!=0 or fast)
  rings={}
  for i in range(n):
   l,c,*v=map(int,next(lines).split())
   assert l not in rings and len(set(v))==len(v)==c
   candidates=set()
   for r in range(1,l):
    x=(d*r**4-A*(r**3+r*r+r+1))%l; w=(K+T*r)%l
    f=(B*r**4-157)%l
    if x and f!=x:
     candidates.add(r if kind=='direct' else w*pow(x,-1,l)%l)
    elif not x and not w and not f:
     candidates.update([r] if kind=='direct' else range(l))
   assert candidates==set(v)
   if kind=='direct':candidates={(r-y)%l for r in candidates}
   rings[l]=sorted(candidates)
  assert len(rings)==303
  keys=list(rings)[:8]; assert keys==[2,3,5,7,11,13,17,19]
  m=prod(keys); coeff=[m//l*pow(m//l,-1,l) for l in keys]
  wheel=sorted(sum(x*y for x,y in zip(r,coeff))%m for r in itertools.product(*(rings[l] for l in keys)))
  assert len(wheel)==len(set(wheel))
  yield name,m,wheel,split-y,cap
def positions(lo,hi,m,wheel):
 return sum((hi-r)//m-(lo-1-r)//m for r in wheel)
for name,m,wheel,direct,cap in plan('inverse'):
 path=P(f'ae-t22-quartic-inverse-{name}-v2.out')
 if not path.exists(): print('PENDING',path); continue
 lines=path.read_text().splitlines()
 kind,n,*v=lines[0].split();v=list(map(int,v))
 assert kind=='RECEIPT' and n==name and v==[1,cap,m,len(wheel),positions(1,cap,m,wheel),0,0] and len(lines)==2,(kind,n,v)
 prefix,n,*vals=lines[1].split()
 counts={int(a):int(b) for a,b in map(lambda s:s.split(':'),vals)}
 assert prefix=='FILTERS' and n==name and len(vals)==len(counts) and all(k>19 and w>0 for k,w in counts.items()) and sum(counts.values())==v[4]
 print('VERIFIED',kind,n,cap,v[4],0)
for name,m,wheel,direct,cap in plan('direct'):
 if name=='square':
  paths=[P('ae-t22-quartic-direct-square-int.out')]
 else:
  paths=sorted(P('ae-t22-direct-trap-int-shards').glob('*.out'),key=lambda p:int(p.name.split('-')[0]))
 if not paths or not all(p.exists() for p in paths):
  print('PENDING direct',name);continue
 lo0=0;stats=Counter()
 for p in paths:
  [line]=p.read_text().splitlines();kind,n,*v=line.split();lo,hi,mm,rows,checked,fallback,exact=map(int,v)
  assert kind=='DIRECT-INT' and n==name and lo==lo0 and lo<=hi and hi<direct
  assert mm==m and rows==len(wheel) and checked==positions(lo,hi,m,wheel) and fallback<=checked and exact==0
  lo0=hi+1;stats.update(dict(checked=checked,fallback=fallback))
 if lo0!=direct:print('PENDING direct',name,lo0,'of',direct);continue
 print('VERIFIED DIRECT',name,direct,dict(stats))
