from math import prod,gcd,isqrt
from itertools import product
from collections import Counter
# Genuine positive control for both-even exteriors: 5*3²*7²=2205, excess 36.
# With H=45, sigma(H)=78 and deficiency 12, the E=36 q-band contains 7,
# and the lower two-square prefix attains the target exactly.
assert (78-36+11)//12 <= 7 <= (2*45-1)//12
assert 78*(7*7+7+1)-2*45*7*7 == 36
P=(5,7,11,13,17,19,29,31);Q=524309;LIMIT=1500000
sieve=bytearray(b'\x01')*(LIMIT+1);sieve[:2]=b'\x00\x00'
for r in range(2,isqrt(LIMIT)+1):
 if sieve[r]:st=r*r;sieve[st::r]=b'\x00'*(((LIMIT-st)//r)+1)
pr=[p for p in range(Q,LIMIT+1) if sieve[p]]
sigma=lambda p,e:(p**(e+1)-1)//(p-1)
# Includes every exponent not yet rejected by certified small output factors.
A=[(12,0),(16,0),(18,0),(22,0),(30,0),(38,1)]
B=[(6,0),(8,0),(12,0),(18,0),(26,0),(30,0),(34,0),(38,1)]
C=[(18,0),(22,0),(30,0),(38,1)]
for counter,(v7,v13,v29) in enumerate(product(A,B,C),1):
 ex=(1,v7[0],39,v13[0],2,3,v29[0],1);tail=(0,v7[1],1,v13[1],0,0,v29[1],0)
 xs=[p**e for p,e in zip(P,ex)];y=prod(xs);S=prod(sigma(p,e) for p,e in zip(P,ex));un=S;ud=y
 for r,x,t in zip(P,xs,tail):
  if t:un*=r*x;ud*=r*x-1
 gg=gcd(un,ud);un//=gg;ud//=gg
 if S>=2*y:print('core nondef',ex,flush=True);continue
 if un*Q*Q<=2*ud*(Q-1)**2:print('core indexlow',ex,flush=True);continue
 assert un<2*ud, ('core upper unbounded',ex)
 assert (2*ud-un)*LIMIT>2*ud and 2*ud*(LIMIT-1)**2-un*LIMIT**2>=0
 cnt=Counter();sample=[]
 for p in pr:
  if un*p*p<=2*ud*(p-1)**2:break
  for a in (2,4):
   hp=y*p**a;sp=S*sigma(p,a);dh=2*hp-sp
   if dh<=0:cnt['prefix_nondef']+=1;continue
   if a==2:uu=un*sigma(p,2);vv=ud*p*p
   else:uu=un*p;vv=ud*(p-1)
   den=2*vv-uu
   if den<=0:cnt['unbounded']+=1;continue
   lo=max(p+1,(sp-10+dh-1)//dh);hi=(2*vv-1)//den
   if lo>hi:continue
   width=hi-lo+1;cnt['rows']+=1;cnt['ints']+=width
   if width>100:cnt['wide']+=1;sample.append((p,a,lo,hi));continue
   for q in range(lo,hi+1):
    if any(q%r==0 for r in (2,3,5,7,11,13,17,19,23,29,31)):continue
    cnt['q_survive']+=1
    E2=sp*(q*q+q+1)-2*hp*q*q
    if E2>10:continue
    upper2=uu*(q*q+q+1)-2*vv*q*q
    if upper2>0:cnt['q2_unresolved']+=1;sample.append((p,a,q,'q2'))
    E4=sp*(q**4+q**3+q*q+q+1)-2*hp*q**4
    if E4<=10:cnt['q4_unresolved']+=1;sample.append((p,a,q,'q4'))
 assert not sample and all(cnt[k]==0 for k in ('unbounded','wide','q2_unresolved','q4_unresolved'))
 assert cnt['rows']==cnt['ints']
 print(counter,ex,tail,dict(cnt),'sample',sample[:2],flush=True)

assert counter==192
