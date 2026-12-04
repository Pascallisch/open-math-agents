from fractions import Fraction as F
from math import gcd,isqrt,prod
from collections import Counter
from functools import cache
from itertools import count
import sys
ps0=(3,5,7,11,13,17,19,23,29,31)
@cache
def isp(q):return q>1 and all(q%i for i in range(2,isqrt(q)+1))
stats=Counter();hits=[]
def run(q):
 ps=ps0+(q,);e=(0,)*len(ps0)+(1,);H=q;S=q+1;U=prod(F(p,p-1) for p in ps);act=tuple(range(len(ps)))
 def rec(h,s,U,e,act,fixedS):
  stats['nodes']+=1
  if s>=2*h or gcd(h,fixedS)>1:return
  blocked=[i for i in act if e[i]==0 and fixedS%ps[i]==0]
  if blocked:
   for i in blocked:U*=F(ps[i]-1,ps[i])
   act=tuple(i for i in act if i not in blocked)
  # Even infinite last prime saturation at the least allowed r cannot produce abundance.
  if U*(q+2)<=2*(q+1):return
  if U<2:
   d=2*h-s;Q=2/(2-U)
   hi=(Q.numerator-1)//Q.denominator;lo=max(q+2,(s-2+d-1)//d)
   if lo>hi:return
   def needed(r):
    if not isp(r) or fixedS%r==0 or U*r<=2*(r-1):return False
    for a in count(1):
     X=r**a;Z=(r*X-1)//(r-1)
     excess=s*Z-2*h*X
     if excess>2:return False
     if U*Z<=2*X:continue
     if not act:
      if excess==2:hits.append((h,q,r,a,e))
      if excess>=0:return False
      continue
     return True
   if hi-lo<=9 or not act:
    if not any(needed(r) for r in range(lo,hi+1)):return
  assert act
  pP,j=min((ps[i]**(e[i]+1),i) for i in act);p=ps[j]
  sig=(pP-1)//(p-1)
  rec(h,s,U*F(pP-1,pP),e,tuple(i for i in act if i!=j),fixedS*sig)
  ne=list(e);ne[j]+=1
  rec(h*p,s//sig*((p*pP-1)//(p-1)),U,tuple(ne),act,fixedS)
 rec(H,S,U,e,act,1)
if __name__=='__main__':
 for q in range(int(sys.argv[1]),int(sys.argv[2])+1):
  if isp(q):
   before=stats['nodes'];run(q);print(q,stats['nodes']-before,stats,len(hits),flush=True)
 print('witnesses',hits)
