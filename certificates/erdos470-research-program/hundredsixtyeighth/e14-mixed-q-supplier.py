#!/usr/bin/env python3
"""Exact all-height mixed-parity cover where the odd block supplies 7."""
from fractions import Fraction as F
from math import prod,isqrt
P=(5,7,89,97);MIN=(2,4,2,4);T=F(3,2)
def prime(p):return p>=2 and all(p%i for i in range(2,isqrt(p)+1))
def I(p,e):return F(sum(p**j for j in range(e+1)),p**e)
core=prod(I(p,e) for p,e in zip(P,MIN));sat=prod(F(p,p-1) for p in P)
assert sat==F(302155,202752)
x=2*sat*F(7027,7026)
assert F(3,3-x)==F(2136803328,13560143)<158
def rmin(r):
 for e in range(2,200,2):
  f=sum(r**j for j in range(e+1))
  if all(f%l for l in (3,5,7,89,97)):return e
 raise AssertionError(('missing minimum',r))
rs=[]
for r in range(17,158):
 if r in P or not prime(r):continue
 e=rmin(r)
 if core*I(r,e)<T:rs.append((r,e))
assert rs==[(71,2),(73,4),(79,4),(83,2),(101,2),(103,4),(107,4),(109,4),(113,2),(127,4),(131,2),(137,4),(139,4),(149,4),(151,6),(157,4)]
def cover(r,emin,q=None):
 ps=(*P,r) if q is None else (*P,r,q)
 floor=(*MIN,emin) if q is None else (*MIN,emin,1)
 steps=[2]*len(ps)
 if q is not None:steps[-1]=4
 stack=[(floor,(1<<len(ps))-1)]; leaves=[];n=0
 while stack:
  es,mask=stack.pop();n+=1
  assert n<=20000,('UNRESOLVED',r,q,es,mask)
  lo=prod(I(p,e) for p,e in zip(ps,es))
  hi=prod(F(p,p-1) if mask>>i&1 else I(p,e) for i,(p,e) in enumerate(zip(ps,es)))
  if q is None and lo>=T:continue
  if hi<T:leaves.append(hi);continue
  if q is not None:
   H=prod(p**e for p,e in zip(ps,es));G=H*(2*lo-3)
   assert G.denominator==1
   if G>7:continue
  if not mask:
   if q is None:raise AssertionError(('unresolved prefix',r,es))
   assert G!=7,('EXACT E14 EQUALITY',r,q,es)
   continue
  _,i=min((p**(e+1),i) for i,(p,e) in enumerate(zip(ps,es)) if mask>>i&1)
  inc=tuple(e+(steps[j] if j==i else 0) for j,e in enumerate(es))
  stack.append((es,mask^(1<<i)));stack.append((inc,mask))
 return (max(leaves) if leaves else None),n
pairs=[]; pnodes=tnodes=0; maxq=F(0)
for r,e in rs:
 hi,n=cover(r,e);pnodes+=n
 if hi is None:continue
 bound=F(3,3-2*hi);maxq=max(maxq,bound)
 assert bound<10577
 for q in range(7027,10578,24):
  if q>=bound or q%7!=6 or q%5==4 or (q+1)%49==0 or q==r or not prime(q):continue
  _,n=cover(r,e,q);pairs.append((r,q));tnodes+=n
expected=[(149,7027),(149,7867),(149,8707),(149,9043),(149,9547),(149,9883),(157,7027),(157,7867)]
assert pairs==expected and pnodes==50 and tnodes==58
print('r exponent floors:',rs)
print('prefix nodes',pnodes,'maximum q bound',maxq)
print('terminal pairs',pairs,'terminal nodes',tnodes,'unresolved 0; exact matches 0')
