from fractions import Fraction as F
from math import prod
import json, sys
source=json.load(open(sys.argv[1]))
way=sys.argv[2]
i=int(sys.argv[3])
before=source[way][1][i]
P=before['P'];steps=before['steps']
def rep(p,e):return (p**(e+1)-1)//(p-1)
def window(A,free,lo,hi):
 primes=(5,7,*P)
 if any(rep(p,e)%q==0 for i,(p,e) in enumerate(zip(P,A)) if i not in free for q in primes if p!=q): return None
 lower=F(192,105)*prod(F(rep(p,e),p**e) for p,e in zip(P,A))
 if lower>=2:return None
 upper=F(192,105)*prod(F(p,p-1) if j in free else F(rep(p,e),p**e) for j,(p,e) in enumerate(zip(P,A)))
 lo=max(lo,int(2/(2-lower)))
 if lo>hi:return None
 T=105*prod(p**e for p,e in zip(P,A))
 def may(p):return upper*F(p,p-1)**2>=2-F(6,T*p*p)
 if not may(lo):return None
 if not may(hi):
  a,b=lo,hi
  while a+1<b:
   m=(a+b)//2
   if may(m):a=m
   else:b=m
  hi=a
 return dict(P=P,A=A,steps=steps,free=free,lo=lo,hi=hi)
def kids(z,i):
 E=z['A'];F=z['free'];N=E[:];N[i]+=steps[i]
 return [r for r in (window(E[:],[j for j in F if i!=j],z['lo'],z['hi']),window(N,F[:],z['lo'],z['hi'])) if r is not None]
def width(z):return z['hi']-z['lo']+1
left=window(before['A'],before['free'],before['lo'],before['hi'])
for p in left['free']:
 after=kids(left,p)
 print(p,P[p],[(v['A'],v['free'],v['lo'],v['hi'],width(v)) for v in after],sum(map(width,after)))
def refine(z,count=0):
 if count>=20:return [z]
 choices=[(i,kids(z,i)) for i in z['free']]
 if not choices:return [z]
 for i,K in choices:
  if not K:return []
 for i,K in choices:
  if len(K)==1:return refine(K[0],count+1)
 # Split just when the actual window overlap is small relative to their union.
 i,K=min(choices,key=lambda c:sum(map(width,c[1])))
 if sum(map(width,K))*10>width(z)*12:return [z]
 return [u for x in K for u in refine(x,count+1)]
rows=refine(left)
print('refined',len(rows))
for v in rows:print(v['A'],v['free'],v['lo'],v['hi'],width(v))
if len(sys.argv)>4:
 json.dump({'refined':[0,rows]},open(sys.argv[4],'w'),indent=2)
