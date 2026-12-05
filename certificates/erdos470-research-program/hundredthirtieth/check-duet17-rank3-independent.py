from fractions import Fraction as F
from sympy import primerange
I=F(8633,8064);Imin=I-F(1,8064*17*19*23)
def idx(p,e):return F(p**(e+1)-1,(p-1)*p**e)
def last_b(x,q):
 if x*F(q,q-1)<I:return None
 b=1
 while x*idx(q,b)<I:b+=1
 return b-1
pairs=[]
for p in primerange(17,44):
 for q in primerange(p+1,10000):
  if q in (89,97):continue
  if F(p,p-1)*F(q,q-1)**2<=Imin:break
  if idx(p,1)*idx(q,1)>=I:continue
  if F(p,p-1)*F(q,q-1)<I:
   rho=F(p,p-1)*F(q,q-1);p_cut=0
  else:
   t=last_b(F(p,p-1),q)
   assert t is not None
   a=1
   while idx(p,a)*idx(q,t+1)<I:a+=1
   p_cut=a;rho=F(p,p-1)*idx(q,t) if t>=1 else F(0)
   for aa in range(1,a):
    b=last_b(idx(p,aa),q)
    if b is None:rr=idx(p,aa)*F(q,q-1)
    elif b>=1:rr=idx(p,aa)*idx(q,b)
    else:continue
    rho=max(rho,rr)
  assert rho<I
  cap=rho//(I-rho)+1
  pairs.append((p,q,int(cap),p_cut))
print('pairs',len(pairs),'largest r cap',max(x[2] for x in pairs),'largest p cutoff',max(x[3] for x in pairs));print('caps',sorted(pairs,key=lambda t:t[2],reverse=True)[:5])
import time
primes=[int(x) for x in primerange(17,max(x[2] for x in pairs)+1) if x not in (89,97)]
ntr=leaves=nodes=0;start=time.time();maxf=0
for p,q,cap,_ in pairs:
 for r in primes:
  if r<=q or r>cap:continue
  ps=(p,q,r)
  if idx(p,1)*idx(q,1)*idx(r,1)>=I:continue
  if F(p,p-1)*F(q,q-1)*F(r,r-1)<=Imin:continue
  ntr+=1; seen=set()
  def visit(es,ratio):
   global leaves,nodes,maxf
   if es in seen:return
   seen.add(es);nodes+=1
   free=[i for i,e in enumerate(es) if e==0]
   if not free:
    leaves+=1;V=1; sig=1
    for z,e in zip(ps,es):V*=z**e;sig*=(z**(e+1)-1)//(z-1)
    if 8633*V-8064*sig==1: raise RuntimeError(('FOUND',ps,es,V))
    return
   if ratio<=I:return
   a=1
   while True:
    x=ratio
    for i in free:x*=1-F(1,ps[i]**(a+1))
    if x>I:break
    a+=1
   maxf=max(maxf,a)
   for i in free:
    for e in range(1,a):
     es2=list(es);es2[i]=e
     visit(tuple(es2),ratio*(1-F(1,ps[i]**(e+1))))
  visit((0,0,0),F(p,p-1)*F(q,q-1)*F(r,r-1))
print('triples',ntr,'visited',nodes,'full leaves',leaves,'max shell',maxf,'seconds',round(time.time()-start,3),'no d1')
