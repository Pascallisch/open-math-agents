#!/usr/bin/env python3
"""Exact mixed-parity cover where the even fresh block uniquely supplies 7."""
from fractions import Fraction as F
from math import prod,isqrt
P=(5,7,89,97);MIN=(2,4,2,4);T=F(3,2)
def prime(p):return p>=2 and all(p%i for i in range(2,isqrt(p)+1))
def I(p,e):return F(sum(p**j for j in range(e+1)),p**e)
core=prod(I(p,e) for p,e in zip(P,MIN));sat=prod(F(p,p-1) for p in P)
assert sat==F(302155,202752)
small=[q for q in range(17,163) if prime(q) and q not in P and q%24==19 and q%7 in (2,4,5)]
assert small==[19,67] and (19+1)%5==0 and core*I(67,1)>T
x=2*sat*F(163,162);rbound=F(3,3-x)
assert rbound==F(49268736,17471)<2821
def rmin(r):
 if r%7==1:return (6,14)
 if r%7 in (2,4) and r%3==2 and pow(r,3,49)!=1:return (2,6)
 return None
rs=[]
for r in range(17,2821):
 if r>=rbound or r in P or not prime(r):continue
 z=rmin(r)
 if z and core*I(r,z[0])<T:rs.append((r,*z))
assert len(rs)==120
def cover(r,e0,step,q=None):
 ps=(*P,r) if q is None else (*P,r,q)
 floor=(*MIN,e0) if q is None else (*MIN,e0,1)
 steps=[2,2,2,2,step]+([] if q is None else [2])
 stack=[(floor,(1<<len(ps))-1)];leaves=[];nodes=0
 while stack:
  es,mask=stack.pop();nodes+=1
  assert nodes<=10000,('UNRESOLVED',r,q,es,mask)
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
 return (max(leaves) if leaves else None),nodes
qpool=[q for q in range(163,10578) if prime(q) and q%24==19 and q%7 in (2,4,5) and all((q+1)%p for p in P)]
assert len(qpool)==58
pnodes=tnodes=pairs=0;maxbound=F(0)
for r,e,step in rs:
 hi,n=cover(r,e,step);pnodes+=n
 if hi is None:continue
 bound=F(3,3-2*hi);maxbound=max(maxbound,bound)
 assert bound<10577
 for q in qpool:
  if q>=bound:break
  if q==r:continue
  _,n=cover(r,e,step,q);pairs+=1;tnodes+=n
assert pnodes==134 and pairs==210 and tnodes==1046 and maxbound==F(639360000,60451)
print('small q',small,'q19 excluded by 5 and q67 minimum overshoots')
print('r candidates',len(rs),'prefix nodes',pnodes,'derived max q',maxbound)
print('global overinclusive q pool',len(qpool),'endpoint cases',pairs,'nodes',tnodes,'unresolved 0; exact matches 0')
