from fractions import Fraction as F
from math import prod,isqrt
from collections import Counter
from functools import lru_cache
M=5*7**4*11**5*13**6*29*31**3
sM=prod((p**(a+1)-1)//(p-1) for p,a in [(5,1),(7,4),(11,5),(13,6),(29,1),(31,3)])
base=F(sM,M)
divs=[1]
for p,a in [(5,1),(7,4),(11,5),(13,6),(29,1),(31,3)]:
    divs=[d*p**e for d in divs for e in range(a+1)]
divs.sort()
assert divs[-1]==M and sum(divs)==sM
r=1
for d in divs[:17]:r|=r<<d
total=sum(divs[:17]);fringe=34
assert total==1033 and all(r>>i&1 for i in range(fringe,total-fringe+1))
for d in divs[17:-1]:
    assert d<=total-2*fringe+1
    total+=d
assert total==sM-M
for t in range(5,32):
    assert F(1,t)-sum(F(1,u) for u in divs if u>t)<=F(1,32)
assert sM-M-2*fringe+1 >= F(19,32)*M
assert 17*F(sM-M,M)>2
print('base',M,'proper divisors',len(divs)-1,'central fringe',fringe,'reciprocal gap certificate bound',32)

free=[17,19];C=34;cut=249068131;stats=Counter();bad=[]
@lru_cache(None)
def isp(q):return q>1 and all(q%d for d in range(2,isqrt(q)+1))
def rec(es,fixed):
 stats['boxes']+=1
 hmin=M*prod(p**a for p,a in zip(free,es))
 c=F(C,hmin)
 L=base*prod(F(p**(a+1)-1,p**a*(p-1)) for p,a in zip(free,es))
 U=base*prod(F(p**(a+1)-1,p**a*(p-1)) if fix else F(p,p-1) for p,a,fix in zip(free,es,fixed))
 qmax=2/(2-U)
 last=(qmax.numerator-1)//qmax.denominator
 assert (2-U)*cut>=1+c
 rmin=(L-c)/(2-L);first=max(cut,rmin.numerator//rmin.denominator+1)
 # All smaller q in the range produce hp with excess in the lower interval.
 def inspect(q):
  if not isp(q):return True
  S=1;Q=1
  for a in range(1,8):
   Q*=q; S+=Q
   e=L*S-2*Q; v=U*S-2*Q
   if v<=0:continue
   if (e>=c and (S-1)*U-2*Q<=-1-c) or (e>=1+c and (S-1)*U-2*Q<=-c):
    stats['corrected row '+str(a)]+=1
    if a>=2:print('successful higher row',es,fixed,q,a)
    return True
   return False
  return False
 if last-first<=12 and all(inspect(q) for q in range(first,last+1)):
  stats['cleared']+=1;return
 candidates=[(p**(a+1),i) for i,(a,p,f) in enumerate(zip(es,free,fixed)) if not f]
 if not candidates or min(candidates)[0]>10**150:
  bad.append((es,fixed,first,last,[q for q in range(first,last+1) if isp(q) and not inspect(q)] if last-first<15 else None));return
 _,i=min(candidates)
 z=list(fixed);z[i]=True
 rec(es,tuple(z))
 z=list(es);z[i]+=1
 rec(tuple(z),fixed)
rec((6,6),(False,False));print(stats,'uncleared',len(bad),bad[:10],flush=True)

assert not bad
