from math import prod,isqrt
from collections import Counter
P=2600000
sieve=bytearray(b'\x01')*(P+1);sieve[:2]=b'\x00\x00'
for r in range(2,isqrt(P)+1):
 if sieve[r]:
  st=r*r;sieve[st::r]=b'\x00'*(((P-st)//r)+1)
primes=[p for p in range(524309,P+1) if sieve[p]]
F=[(3,9),(7,3),(19,2),(13,22)]
y=prod(r**e for r,e in F);S=prod(sum(r**k for k in range(e+1)) for r,e in F)
G=3**9*7**3*19**2; SG=sum(3**k for k in range(10))*sum(7**k for k in range(4))*sum(19**k for k in range(3));Rn=13*SG;Rd=12*G
assert (2*Rd-Rn)*P>2*Rd and (2*Rd-Rn)*P*P-4*Rd*P+2*Rd>0
C=Counter();fails=[]
for p in primes:
 if (2*Rd-Rn)*p*p-4*Rd*p+2*Rd>=0:break
 C['primes']+=1
 for a in (1,2,3):
  h=y*p**a;sh=S*sum(p**k for k in range(a+1));dh=2*h-sh
  if dh<=0:C[f'a{a}_floor_nondef']+=1;continue
  # a=1 or 2 exact; a=3 represents all a>=3.
  if a<3:un=Rn*sum(p**k for k in range(a+1));ud=Rd*p**a
  else:un=Rn*p;ud=Rd*(p-1)
  den=2*ud-un
  if den<=0:fails.append(('unbounded',p,a));continue
  qlo=max(p+1,(sh-18+dh-1)//dh);qhi=(2*ud-1)//den
  if qlo>qhi:C[f'a{a}_empty']+=1;continue
  if qhi-qlo>10000:fails.append(('wide',p,a,qlo,qhi));continue
  C[f'a{a}_rows']+=1;C[f'a{a}_integers']+=qhi-qlo+1
  for q in range(qlo,qhi+1):
   if q%2==0 or q%3==0 or q%5==0 or q%7==0 or q%11==0 or q%13==0 or q%19==0:continue
   C[f'a{a}_filtered']+=1
   # q^1: if max attainable index is deficient, or min excess >18, close.
   upper_q1=un*(q+1)-2*ud*q
   floor_q1=sh*(q+1)-2*h*q
   if upper_q1>=0 and floor_q1<=18:fails.append(('q1',p,a,q,floor_q1,upper_q1))
   floor_q2=sh*(q*q+q+1)-2*h*q*q
   if floor_q2<=18:fails.append(('q2',p,a,q,floor_q2))
print('tail',dict(C),'failure_count',len(fails),'first',fails[:10])
assert not fails
