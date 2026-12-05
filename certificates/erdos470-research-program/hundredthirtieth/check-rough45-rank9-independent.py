from fractions import Fraction as F
from sympy import primerange
from math import prod
import hashlib
T=F(15,13);pr=list(primerange(43,500))
def sat(ps):return prod((F(q,q-1) for q in ps),start=F(1))
R8=sat(pr[:8]);assert R8<T
cap=T/(T-R8);print('qcap',cap,float(cap),flush=True)
pool=[q for q in pr if q<cap]
ns=nv=nc=0;digest=hashlib.sha256()
def supports(start,need,x,path):
 if not need:
  yield tuple(path),x;return
 for i in range(start,len(pool)-need+1):
  if x*sat(pool[i:i+need])<=T:break
  yield from supports(i+1,need-1,x*F(pool[i],pool[i]-1),path+[pool[i]])
for qs,whole in supports(0,9,F(1),[]):
 ns+=1;seen=set();cand=set()
 def visit(es,ratio):
  if es in seen:return
  seen.add(es)
  if ratio<=T:return
  free=[i for i,e in enumerate(es) if not e]
  if not free:cand.add(es);return
  level=1
  while True:
   x=ratio
   for i in free:x*=1-F(1,qs[i]**(level+1))
   if x>T:break
   level+=1
  cand.add(tuple(e or level for e in es))
  for i in free:
   for e in range(1,level):
    z=list(es);z[i]=e
    visit(tuple(z),ratio*(1-F(1,qs[i]**(e+1))))
 visit((0,)*9,whole)
 nc+=len(cand)
 def index(es):return prod((F(q**(e+1)-1,(q-1)*q**e) for q,e in zip(qs,es)),start=F(1))
 for es in sorted(cand):
  if any(e>1 and index(es[:i]+(e-1,)+es[i+1:])>T for i,e in enumerate(es)):continue
  U=prod(q**e for q,e in zip(qs,es));sig=prod((q**(e+1)-1)//(q-1) for q,e in zip(qs,es))
  delta=13*sig-15*U
  assert delta>0 and delta not in (6,7),(qs,es,delta)
  digest.update((str((qs,es,delta))+'\n').encode());nv+=1
 if ns%50==0:print('progress',ns,'cover',nc,'minimal',nv,flush=True)
print('total',ns,'cover',nc,'minimal',nv,'sha256',digest.hexdigest(),flush=True)
