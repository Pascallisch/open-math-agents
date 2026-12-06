"""Independent next-lane exact compatibility for the even bases after one ramified block."""
from pathlib import Path
from math import isqrt,gcd
from collections import defaultdict
cap=15991
def isprime(x):return x>1 and all(x%d for d in range(2,isqrt(x)+1))
def rep(p,n):return (p**n-1)//(p-1)
ps=[p for p in range(3,cap+1,2) if isprime(p)]
setps=set(ps)
pure={}
for p in ps:
 if p*p+p+1>7995:break
 for n in range(3,20,2):
  R=rep(p,n)
  if R>7995:break
  if n in setps and R in setps and R>=317:pure[R]=(p,n)
def divs(n):
 return sorted({d for i in range(1,isqrt(n)+1) if not n%i for d in (i,n//i)})
def rem(p,n,l):
 V=rep(p,n)
 assert V%l==0
 while not V%l:V//=l
 return V
def support(A,B):
 g=gcd(A,B)
 if g==1:return False
 for v in (A,B):
  while (d:=gcd(v,g))>1:v//=d
  if v>1:return False
 return True
start=Path(__file__).with_name('ramified-pilot-20m.out')
todo=defaultdict(list)
for line in start.read_text().splitlines():
 if line.startswith('pending '):
  l,p=map(int,line.split()[1:]);todo[l].append(p)
assert sum(map(len,todo.values()))==293
checked=0;matches=[];pure_lane=[]
for l,rs in sorted(todo.items()):
 if l in pure:
  for r in rs:pure_lane.append((l,r,pure[l]))
  continue
 dv=[d for d in divs(l-1) if d%2==1]
 # Outside the pure-lane, R_q(p)=l is impossible for any other prime
 # base. Thus an unramified occurrence at order q cannot lift to q^2.
 candidates=[]
 for p in ps:
  if p==l:continue
  if p%l==1:n=l
  else:
   n=next(d for d in dv if pow(p,d,l)==1) if pow(p,dv[-1],l)==1 else 0
   if not (n in setps or n>0 and isqrt(n)**2==n and isqrt(n) in setps):continue
  V=rem(p,n,l)
  if V>1:candidates.append((p,n,V))
 for r in rs:
  U=rem(r,l,l)
  for p,n,V in candidates:
   if p==r:continue
   checked+=1
   if support(U,V):matches.append((l,r,p,n))
print('second mixed comparisons',checked,'support matches',matches)
print('possible pure-small-output lanes',len(pure_lane),pure_lane)
assert len(pure)==5
