#!/usr/bin/env python3
"""All 4096 mixed cores, independent two-even-block factor inverse."""
from math import isqrt
from sympy import primerange,isprime
P=[(23,4),(43,4),(67,4),(79,4),(83,2),(89,2),(101,2),(103,4),(107,4),(127,4),(131,2),(139,4)]
blocks=[(p**a,sum(p**j for j in range(a+1))) for p,a in P]
counts={'cores':0,'first_prime':0,'crossing_bases':0,'crossing_exponents':0,'crossing_last_primes':0,'slots':0,'prime_pairs':0,'power_tests':0,'factor_divides':0,'matches':0}
# A first prime p must obey S p² > 2T (p−1)².
def pmax(T,S):
 d=2*T-S
 z=(2*T+isqrt(2*T*S))//d
 while S*z*z<=2*T*(z-1)**2:z-=1
 while S*(z+1)**2>2*T*z*z:z+=1
 return z
cores=[]; maxp=0
for mask in range(4096):
 T=21609;S=36413; used=set()
 for i,(p,a) in enumerate(P):
  if mask>>i&1:
   x,f=blocks[i];T*=x;S*=f;used.add(p)
 assert S<2*T
 m=pmax(T,S);maxp=max(maxp,m);cores.append((mask,T,S,used,m))
plist=list(primerange(11,maxp+1))
def save_hit(mask,p,a,r,b,T,S):
 x=p**a;y=r**b
 assert S*sum(p**j for j in range(a+1))*sum(r**j for j in range(b+1))-2*T*x*y==5
 print('MATCH',mask,p,a,r,b,flush=True);counts['matches']+=1
for mask,T,S,used,mp in cores:
 counts['cores']+=1
 if mask%512==0:print('progress',mask,counts,flush=True)
 for p in plist:
  if p>mp:break
  if p in used:continue
  T2=T*p*p;S2=S*(p*p+p+1);d2=2*T2-S2
  if d2<=0:continue
  counts['first_prime']+=1
  C=2*T*(p-1)-S*p
  assert C!=0
  if C<0:
   counts['crossing_bases']+=1
   x=p*p;F=p*p+p+1;a=2
   while S*F<2*T*x:
    counts['crossing_exponents']+=1
    U=T*x;W=S*F;d=2*U-W
    r=W//d+1
    if r>p and r not in used and isprime(r) and r*d<2*U:
     counts['crossing_last_primes']+=1
     e=-d; b=0
     while e<0:
      e=e*r+W;b+=1
     if e==5 and b%2==0:save_hit(mask,p,a,r,b,T,S)
    x*=p*p;F=F*p*p+p+1;a+=2
   continue
  low=max(p+1,S2//d2+1)
  high=(S*p+C-1)//C
  if high<low:continue
  counts['slots']+=high-low+1
  for r in primerange(low,high+1):
   if r in used:continue
   counts['prime_pairs']+=1
   h=S*p*r-2*T*(p-1)*(r-1)
   assert h>0
   D=S*r; C1=S*p
   K=(p-1)*(r-1)*(2*T*S+5*h)
   assert K>0
   x=p*p;a=2
   while h*x-D<=K:
    u=h*x-D
    if u>0:
     counts['power_tests']+=1
     if K%u==0:
      counts['factor_divides']+=1
      v=K//u
      if (v+C1)%h==0:
       y=(v+C1)//h;z=y;b=0
       while z and z%r==0:z//=r;b+=1
       if z==1 and b>=2 and b%2==0:save_hit(mask,p,a,r,b,T,S)
    x*=p*p;a+=2
print('FINAL',counts,flush=True)
