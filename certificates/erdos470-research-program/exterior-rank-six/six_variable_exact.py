from math import prod,isqrt
from collections import Counter
P=2600000
sieve=bytearray(b'\x01')*(P+1);sieve[:2]=b'\x00\x00'
for r in range(2,isqrt(P)+1):
 if sieve[r]:
  st=r*r;sieve[st::r]=b'\x00'*(((P-st)//r)+1)
primes=[p for p in range(524309,P+1) if sieve[p]]
for b in range(4,22,2):
 F=[(3,9),(7,3),(19,2),(13,b)]
 y=prod(r**e for r,e in F);S=prod(sum(r**i for i in range(e+1)) for r,e in F);D=2*y-S
 assert D>0 and D*P>2*y and D*P*P-4*y*P+2*y>0
 counts=Counter();fail=[]
 for p in primes:
  if D*p*p-4*y*p+2*y>=0:break
  counts['p']+=1
  for a in (1,2):
   h=y*p**a;sh=S*sum(p**k for k in range(a+1));dh=2*h-sh
   if dh<=0:counts[f'a{a}_nondef']+=1;continue
   for E in (6,18):
    q,rem=divmod(sh-E,dh)
    if rem==0 and q>p:fail.append(('q1',p,a,q,E))
   q,rem=divmod(2*h,dh)
   if rem==0 or q<=p:continue
   e2=sh*(q*q+q+1)-2*h*q*q
   if e2<=18:fail.append(('q2',p,a,q,e2))
  h=y*p**3;sh=S*(p**3+p*p+p+1);dh=2*h-sh
  if dh<=0:counts['tail_nondef']+=1;continue
  den=D*p-2*y
  if den<=0:fail.append(('unbounded',p));continue
  qlo=max(p+1,(sh-18+dh-1)//dh);qhi=(2*y*(p-1)-1)//den
  if qlo>qhi:counts['empty']+=1;continue
  counts['rows']+=1;counts['ints']+=qhi-qlo+1
  if qhi-qlo>10000:fail.append(('wide',p,qlo,qhi));continue
  for q in range(qlo,qhi+1):
   if any(q%r==0 for r in (2,3,5,7,11,13,19)):continue
   w1=S*p*(q+1)-2*y*(p-1)*q
   if w1>=0:fail.append(('w1',p,q,w1))
   e2=sh*(q*q+q+1)-2*h*q*q
   if e2<=18:fail.append(('tailq2',p,q,e2))
   counts['filtered']+=1
 print('b',b,dict(counts),'failed',len(fail),'first',fail[:3],flush=True)
 assert not fail
