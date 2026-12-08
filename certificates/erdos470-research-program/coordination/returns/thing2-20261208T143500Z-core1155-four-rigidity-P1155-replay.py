# Signed: Thing 2. Exact all-height test of the last four-block lane for P=1155.
from math import isqrt,prod
from fractions import Fraction as F
from collections import Counter
P=1155
S=2*P-6
def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def geo(p,e):return (p**(e+1)-1)//(p-1)
records=Counter()
hits=[]
for r in range(P-2,4*P//3,2):
 for d,c,rm,j in [(6,2,5,-2),(6,4,1,2),(10,4,1,2),(10,6,1,2)]:
  q,s,E=r+c,r+d,P+r+j
  if r%6!=rm or E>=r+q or not all(map(prime,(r,q,s))):continue
  gap=F(3,P)-F(1,r)-F(1,q)-F(1,s)
  assert gap>0
  hi=(gap.denominator-1)//gap.numerator
  low=max(s+1,E+1,r+P-9)
  if hi<low:continue
  records['first triples']+=1
  for t in range(low|1,hi+1,2):
   if not prime(t):continue
   records['prime supports']+=1
   ps=(r,q,s,t)
   stack=[((1,)*4,15)]
   while stack:
    h,mask=stack.pop()
    records['boxes']+=1
    N=P*prod(p**a for p,a in zip(ps,h))
    sig=S*prod(geo(p,a) for p,a in zip(ps,h))
    floorE=sig-2*N
    if floorE>E:
      records['above exact E']+=1; continue
    if mask==0:
      records['leaves']+=1
      if floorE==E:hits.append((ps,h,E))
      continue
    u=S; v=P
    free=[i for i in range(4) if mask>>i&1]
    for i,(p,a) in enumerate(zip(ps,h)):
      if i in free:u*=p;v*=p-1
      else:u*=geo(p,a);v*=p**a
    if u<=2*v:
       records['never abundant']+=1; continue
    i=min(free,key=lambda i:(h[i],i))
    raised=list(h);raised[i]+=1
    stack.append((h,mask^(1<<i)))
    stack.append((tuple(raised),mask))
assert not hits,hits
print(dict(records), 'hits',hits)
