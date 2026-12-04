from fractions import Fraction as F
from math import isqrt
from functools import lru_cache
I0=F(135,124)
def prime(n):return n>=2 and all(n%t for t in range(2,isqrt(n)+1))
ps=[p for p in range(13,502) if prime(p) and p!=31]
assert (135-124*F(37,36)**3)*13*17*19>1
assert (135-124*F(13,12)*F(503,502)**2)*13*17*19>1
@lru_cache(None)
def sig(p,a):
 return F(p,p-1) if not a else F(p**(a+1)-1,(p-1)*p**a)
def bounded(p,q):
 A=[]
 def step(a,b):
  v=sig(p,a)*sig(q,b)
  if v<I0:
   A.append((a,b,1+int(136/(135-124*v))));return
  assert v!=I0
  if a and b:return
  if a:
   j=1
   while sig(p,a)*sig(q,j)<I0:step(a,j);j+=1
  elif b:
   i=1
   while sig(p,i)*sig(q,b)<I0:step(i,b);i+=1
  else:
   j=1
   while sig(p,j)*sig(q,j)<I0:j+=1
   for i in range(1,j):step(i,0);step(0,i)
 step(0,0)
 return A
rows=[]
for p in ps:
 if p>=37:break
 for q in ps:
  if q<=p:continue
  caps=bounded(p,q)
  for a,b,rmax in caps:
   if rmax>q:rows.append((p,q,a,b,rmax))
print('pairs',len(set(z[:2] for z in rows)),'boxes',len(rows),'cumulative integer lengths',sum(z[-1]-z[1] for z in rows),'largest',sorted(rows,key=lambda t:-t[-1])[:15],flush=True)
from collections import Counter
pr=[r for r in range(13,max(z[-1] for z in rows)+1) if prime(r) and r!=31]
checks=Counter();hits=set(); seen=set()
def visit(bases,exps):
 key=(bases,exps)
 if key in seen:return
 seen.add(key)
 H=S=1;free=[]
 for i,(p,a) in enumerate(zip(bases,exps)):
  if a:H*=p**a;S*=(p**(a+1)-1)//(p-1)
  else:free.append(i)
 if not free:
  if 135*H-124*S==1:hits.add(key)
  return
 if len(free)==1:
  checks['terminal']+=1
  j=free[0];p=bases[j];d=135*H-124*S
  v=d*(p-1)-124*S;u=p-1-124*S
  assert v
  if u%v:return
  n=u//v;a=0
  while n>1 and n%p==0:n//=p;a+=1
  if n==1 and a:
   aa=list(exps);aa[j]=a
   visit(bases,tuple(aa))
  return
 checks['box']+=1
 limit=F(S,H)
 for j in free:limit*=sig(bases[j],0)
 assert limit!=I0
 m=1
 while 1:
  V=H;W=S
  for j in free:
   p=bases[j];V*=p**m;W*=(p**(m+1)-1)//(p-1)
  if limit>I0 and 124*W>=135*V:break
  if limit<I0 and (135-124*limit)*V>1:break
  m+=1
 for j in free:
  for a in range(1,m):
   ee=list(exps);ee[j]=a;visit(bases,tuple(ee))
for p,q,a,b,rmax in rows:
 for r in pr:
  if q<r<=rmax:visit((p,q,r),(a,b,0))
print('distinct prime triples',len(set(bs for bs,ex in seen)),'box counts',checks,'HITS',hits)
