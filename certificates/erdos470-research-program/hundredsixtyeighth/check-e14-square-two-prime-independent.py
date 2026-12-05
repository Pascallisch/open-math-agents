# Independent monotone rectangle replay, no third-party packages.
from fractions import Fraction as F
from math import isqrt,prod
P=(5,7,89,97); E=(2,12,2,36); T=F(3,2)
def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def idx(p,e):return sum((F(1,p**j) for j in range(e+1)),F(0))
AI=prod(idx(p,e) for p,e in zip(P,E)); SAT=prod(F(p,p-1) for p in P)
def typ(q):
 if q%28==1:return 7
 if q%3==2 and q%7 in (2,4) and pow(q,3,49)!=1:return 3
 return 0

def replay(ps,floors,steps,final):
 root=tuple((e,True) for e in floors);pending=[root];n=0;leaves=[]
 while pending:
  row=pending.pop();n+=1
  if n>200000:raise RuntimeError(('unresolved',ps,row))
  lo=F(1);hi=F(1);size=1
  for p,(e,free) in zip(ps,row):
   lo*=idx(p,e);hi*=F(p,p-1) if free else idx(p,e);size*=p**e
  if hi<T:leaves.append(hi);continue
  if not final and lo>T:continue
  if final and size*(2*lo-3)>7:continue
  live=[i for i,(_,active) in enumerate(row) if active]
  if not live:
   assert final and size*(2*lo-3)!=7
   continue
  j=min(live,key=lambda i:(ps[i]-1)*ps[i]**row[i][0]);e,_=row[j]
  fixed=list(row);inc=list(row);fixed[j]=(e,False);inc[j]=(e+steps[j],True)
  pending.extend((tuple(fixed),tuple(inc)))
 return max(leaves,default=None),n
# Independent explicit small-prime witness checks.
witness={23:79,53:409,107:13,113:44983,137:73,179:4603,191:13,197:29,233:7789,281:29}
small=[q for q in range(17,317) if prime(q) and q not in P and typ(q)]
assert set(small)==set(witness)|{29,149}
for q,l in witness.items():
 w=typ(q);f=sum(q**j for j in range(w))//7
 assert prime(l) and f%l==0 and pow((-21)%l,(l-1)//2,l)==l-1
prefix=prod(p**e for p,e in zip((*P,29),(*E,6)))
assert prefix*(2*AI*idx(29,6)-3)>7
# Exceptional q=149 (order three), branch r second.
hi,n=replay((*P,149),(*E,2),(2,2,2,2,6),False)
bound=F(3,1)/(3-2*hi);assert bound==F(639360000,60451)
r0=[r for r in range(17,int(bound)+1) if r<bound and prime(r) and r not in (*P,149) and AI*idx(r,2)<T]
nodes=0
for r in r0:
 _,v=replay((*P,149,r),(*E,2,2),(2,2,2,2,6,2),True);nodes+=v
print('149 r',len(r0),'terminal nodes',nodes)
assert (len(r0),nodes)==(1268,3864)
# Generic q>=317.
M=SAT*F(317,316);rb=T/(T-M);assert rb==F(96104448,321313)
rs=[r for r in range(17,int(rb)+1) if r<rb and prime(r) and r not in P and AI*idx(r,2)<T]
assert len(rs)==41
prefixnodes=0;terminalnodes=0;pairs=0
for r in rs:
 hi,n=replay((*P,r),(*E,2),(2,2,2,2,2),False);prefixnodes+=n
 if hi is None:continue
 bound=F(3,1)/(3-2*hi)
 for q in range(317,int(bound)+1,2):
  if q>=bound or q==r or not prime(q):continue
  z=typ(q)
  if not z:continue
  flo,step=(6,14) if z==7 else (2,6)
  _,n=replay((*P,r,q),(*E,2,flo),(2,2,2,2,2,step),True)
  pairs+=1;terminalnodes+=n
print('generic r',len(rs),'prefixnodes',prefixnodes,'pairs',pairs,'terminalnodes',terminalnodes)
assert (prefixnodes,pairs,terminalnodes)==(75,1164,4032)
