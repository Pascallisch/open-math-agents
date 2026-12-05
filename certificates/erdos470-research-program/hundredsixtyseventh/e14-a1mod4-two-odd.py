#!/usr/bin/env python3
"""Exact all-height cover: two odd fresh blocks, supplier a=1 mod 4."""
from fractions import Fraction as F
from math import prod,isqrt
P=(5,7,89,97); MIN=(2,4,2,4); HALF=F(3,2)
def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def I(p,e):return F(sum(p**j for j in range(e+1)),p**e)
base=prod(I(p,e) for p,e in zip(P,MIN))
sat=prod(F(p,p-1) for p in P)
assert sat==F(302155,202752)
# Every possible q below 181 is 43 or 127 (others are core/forbidden).
small=[q for q in range(17,181) if prime(q) and q not in (89,97) and q%3==1 and q%7 in (1,6) and q%5!=4]
assert small==[43,127]
# Each has q=1 mod 7, forcing a>=13.
assert base*I(43,13)>HALF
assert base/I(5,2)*I(5,4)*I(127,13)>HALF
u=I(5,2)*F(7,6)*F(89,88)*F(97,96)*F(127,126)
assert u<HALF and F(3,3-2*u)==F(34214400,226279)<152
rsmall=[r for r in range(17,152) if prime(r) and r not in (*P,127) and r%3==1 and all((r+1)%p for p in P) and base*F(r+1,r)<HALF]
assert rsmall==[73,103,151] and all(r%8!=5 for r in rsmall)
# For q>=181, even saturations force a finite r range.
x=2*sat*F(181,180);rbound=F(3,3-x)
assert rbound<F(1034)
rs=[r for r in range(17,1034) if r<rbound and prime(r) and r not in P and r%3==1 and all((r+1)%p for p in P) and base*F(r+1,r)<HALF]
assert len(rs)==44
# Exact disjoint branching. An active exponent is either its current value
# or at least the next permitted value; all unspecified exponents saturate.
def cover(r,q,rep):
 ps=(*P,r) if rep else P; floor=(*MIN,3) if rep else MIN
 if q is not None:ps=(*ps,q);floor=(*floor,13 if q%7==1 else 1)
 steps=[2]*len(ps)
 if q is not None:steps[-1]=28 if q%7==1 else 4
 stack=[(floor,(1<<len(ps))-1)]; leaves=[];n=0
 while stack:
  es,mask=stack.pop();n+=1
  assert n<=10000,('unresolved box',r,q,rep,es,mask)
  lo=(F(1) if rep else F(r+1,r))*prod(I(p,e) for p,e in zip(ps,es))
  hi=(F(1) if rep else F(r+1,r))*prod(F(p,p-1) if mask>>i&1 else I(p,e) for i,(p,e) in enumerate(zip(ps,es)))
  if q is None and lo>=HALF:continue
  if hi<HALF:leaves.append(hi);continue
  if q is not None:
   H=(1 if rep else r)*prod(p**e for p,e in zip(ps,es));G=H*(2*lo-3)
   assert G.denominator==1
   if G>7:continue
  if not mask:
   if q is None:raise AssertionError(('unresolved prefix',r,rep,es))
   assert G!=7,('EXACT E14 EQUALITY',r,q,rep,es)
   continue
  _,i=min((p**(e+1),i) for i,(p,e) in enumerate(zip(ps,es)) if mask>>i&1)
  inc=tuple(e+(steps[j] if j==i else 0) for j,e in enumerate(es))
  stack.append((es,mask^(1<<i)));stack.append((inc,mask))
 return (max(leaves) if leaves else None),n
qpool=[q for q in range(181,8424) if prime(q) and q%3==1 and q%7 in (1,6) and q%5 not in (0,4) and (q%7!=6 or (q+1)%49)]
assert len(qpool)==116
prefixes=pnodes=pairs=tnodes=0;maxbound=F(0)
for r in rs:
 for rep in (False,True):
  hi,n=cover(r,None,rep);prefixes+=1;pnodes+=n
  if hi is None:continue
  bound=F(3,3-2*hi);maxbound=max(maxbound,bound)
  assert bound<8423
  for q in qpool:
   if q>=bound:break
   if q==r:continue
   _,n=cover(r,q,rep);pairs+=1;tnodes+=n
assert prefixes==88 and pairs==648 and tnodes==2808
print('small q',small,'q127 candidate partners',rsmall,'q127 eliminated by r mod8')
print('r list',rs)
print('r bases',len(rs),'prefix covers/nodes',prefixes,pnodes,'max q bound',maxbound)
print('global q pool',len(qpool),'endpoint cases/nodes',pairs,tnodes,'unresolved 0; exact matches 0')
