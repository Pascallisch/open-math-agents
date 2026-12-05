#!/usr/bin/env python3
from math import gcd,isqrt,prod

def sigma_factor(f):return prod(sum(p**j for j in range(a+1)) for p,a in f.items())
def cf(num,den):
 out=[]
 while den:out.append(num//den);num,den=den,num%den
 return out

def convergents(cs):
 a0,a1=0,1;b0,b1=1,0;out=[]
 for c in cs:a0,a1=a1,c*a1+a0;b0,b1=b1,c*b1+b0;out.append((a1,b1))
 return out
primes=[p for p in range(3,100,2) if all(p%d for d in range(3,isqrt(p)+1,2))]
count=0
for p in primes:
 for a in range(1,13):
  R=sum(p**j for j in range(1,a));num=2*p**a;den=sum(p**j for j in range(a+1))
  actual=cf(num,den)
  if a==1:expected=[1,2] if p==3 else [1,1,(p-1)//2]
  else:
   expected=([1,2,1] if p==3 else [1,1,(p-3)//2,1,1])+[R//2]+([2] if a%2==0 else [])
  assert actual==expected
  lower={(u,v) for u,v in convergents(actual) if u*den<num*v}
  expected_lower={(1,1)}
  if a>=2:
   expected_lower.add((2*(p-1),p));x=(p-2);y=(p-1)//2;t=gcd(x,y);expected_lower.add((x//t,y//t))
  assert lower==expected_lower
  count+=1
print('exact CF patterns checked:',count)
for N,f in [(945,{3:3,5:1,7:1}),(1575,{3:2,5:2,7:1}),(6825,{3:1,5:2,7:1,13:1}),(49875,{3:1,5:3,7:1,19:1}),(22365,{3:2,5:1,7:1,71:1}),(342225,{3:4,5:2,13:2}),(442365,{3:1,5:1,7:1,11:1,383:1})]:
 S=sigma_factor(f);E=S-2*N
 assert prod(p**a for p,a in f.items())==N and E>0
 for p in f:
  ff=dict(f);ff[p]-=1
  if not ff[p]:del ff[p]
  assert sigma_factor(ff)<2*(N//p)
 least=min(f);tested=0
 for p,a in f.items():
  if p!=least and a!=1:continue
  for q,b in f.items():
   if q==p:continue
   fy={r:e for r,e in f.items() if r not in (p,q)};y=N//(p**a*q**b);SY=sigma_factor(fy);v=y//gcd(y,SY)
   SB=sum(p**j for j in range(a+1))
   assert q*SB<4*p**a*v*v
   tested+=1
 print('primitive control',N,'E',E,'smallest-or-singleton comparisons',tested)
print('All symbolic-pattern and actual-input checks passed.')
