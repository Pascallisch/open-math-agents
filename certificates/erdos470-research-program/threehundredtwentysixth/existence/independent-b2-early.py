from math import gcd,isqrt
from bisect import bisect_right
from hashlib import sha256
import json
X=169**2; H=3*10**32
# Eratosthenes, then the exact output-prime obstruction.
n=2101000
z=bytearray(b'\1')*(n+1);z[0:2]=b'\0\0'
for p in range(2,isqrt(n)+1):
 if z[p]: z[p*p:n+1:p]=b'\0'*((n-p*p)//p+1)
P=[p for p in range(101,n+1,2) if z[p] and all(p%a!=a-1 for a in (5,7,13))]
# First two crossings: polynomial inequalities, independent of x.
first=[]; pairs=[]; live=[]
for p in P:
 if p>211: break
 k=104*(p+1)-105*p
 if k>0:
  first.append(p)
  assert X*k>=8*(p+1)
  continue
 assert 104*(p+1)*14979**4 <=105*p*14978**4
 for q in P[bisect_right(P,p):bisect_right(P,14977)]:
  if 104*(p+1)*(q+1)**4<=105*p*q**4: break
  a=104*(p+1)*(q+1)-105*p*q
  assert a!=0
  if a>0:
   pairs.append((p,q))
   if X*a<8*(p+1)*(q+1): live.append((p,q))
assert first==[101] and len(pairs)==551 and live==[(107,3727),(107,3733)]
outputs=[]
for p,q in live:
 M=105*X*p*q; S=(208*X-16)*(p+1)*(q+1)
 def admissible(r):return S*(r+1)**3+6>=2*M*r**3
 lo,hi=q,2100000
 assert admissible(lo) and not admissible(hi)
 while hi-lo>1:
  mid=(lo+hi)//2
  if admissible(mid):lo=mid
  else:hi=mid
 stages=[0]*5; candidates=[]
 for i in range(bisect_right(P,q),bisect_right(P,lo)):
  r=P[i];stages[0]+=1
  m=M*r;s=S*(r+1);d=2*m-s
  if d<=0:continue
  stages[1]+=1
  if gcd(2*m,s)!=6:continue
  stages[2]+=1
  w=max(P[i+1],s//d+1)
  if d*w*w>=2*s*w+s+6:continue
  stages[3]+=1
  if m*w*(s*(w+1)+6)<=H*(d*w-s):continue
  stages[4]+=1;candidates.append(r)
 outputs.append({'p':p,'q':q,'M':M,'S':S,'deficiency':2*M-S,'rmax_integer':lo,'rmax_allowed_prime':P[bisect_right(P,lo)-1],'stages':stages,'state_sha256':sha256(('\n'.join(map(str,candidates))+'\n').encode()).hexdigest()})
assert [x['stages'][-1] for x in outputs]==[28167,22021]
print(json.dumps({'first':first,'second_count':len(pairs),'live':outputs,'sum':sum(x['stages'][-1] for x in outputs)},indent=2))
