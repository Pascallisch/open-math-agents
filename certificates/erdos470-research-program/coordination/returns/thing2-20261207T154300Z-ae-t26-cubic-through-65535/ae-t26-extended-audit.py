#!/usr/bin/env python3
"""Independent parameter counts and supplier caps for every interval receipt."""
from collections import Counter
from math import isqrt
from pathlib import Path
import json,sys
P=Path
scopes=[tuple(map(int,l.split())) for l in P('ae-t26-extended-scopes.txt').read_text().splitlines()]
assert scopes and scopes[0][0]==8192 and all(b+1==u for (a,b),(u,v) in zip(scopes,scopes[1:]))
nmax=scopes[-1][-1]
rmax=isqrt(isqrt(nmax//2)*nmax*nmax)+1   # all q < D*p^2, D<sqrt(p/2)
sieve=bytearray(rmax+1);primes=[]
for i in range(2,rmax+1):
 if not sieve[i]:
  primes.append(i)
  if i*i<=rmax:sieve[i*i:rmax+1:i]=b'\1'*((rmax-i*i)//i+1)
def prime(n):
 if n<=rmax:return n>=2 and not sieve[n]
 for p in primes:
  if p*p>n:return True
  if n%p==0:return False
 raise ValueError('outside exact trial division coverage')
def valuation_set(n):
 for p in primes:
  if p*p>n:break
  if n%p:continue
  e=0
  while n%p==0:n//=p;e+=1
  yield p,e
 if n>1:yield n,1
def pow_above(b,e,cap):
 r=1
 while e:
  if e%2:
   r*=b
   if r>cap:return True
  e//=2
  if e:b=min(cap+1,b*b)
 return False
def obstructed(h,cap):
 for r,e in valuation_set(h):
  if not e%2:continue
  o=r-1
  while o%2==0:o//=2
  if o==1:
   if pow_above(2*r+1,r-1,cap):return True
  else:
   l=next(valuation_set(o))[0]
   if pow_above(3,l-1,cap):return True
 return False
total=Counter(); completed=0
for low,hi in scopes:
 pth=P(f'ae-t26-extended-receipts/{low}-{hi}.out')
 if not pth.exists():
  if '--partial' not in sys.argv:raise SystemExit(f'missing exact interval {low}–{hi}')
  print('PENDING',low,hi);continue
 j=json.loads(pth.read_text().splitlines()[0]);r=j['stats']
 assert not j['hits'] and r['onlyPrimeQ'] and (r['low'],r['limit'])==(low,hi)
 c=Counter()
 for p in primes:
  if p<low:continue
  if p>hi:break
  for D in range(3,isqrt(p//2)+1,2):
   if 2*D*(D+1)>p or D*p%4!=3:continue
   c['candidateParameters']+=1
   q=D*p*p-(D+1)*p+1-D*D
   if not prime(q):continue
   c['primePairs']+=1
   B=D*p-1;A=B-D;h=B//2;X=p**3;Y=q*q; sX=X+p*p+p+1;sY=Y+q+1
   C=A*sX*sY-B*X*Y
   if not 0<C<min(A*sX,A*sY):continue
   c['strictCrossings']+=1
   c['compositeDenominators']+=not prime(h)
   c['supplierFails']+=obstructed(h,(B*X*Y+C-1)//C)
 assert all(r[k]==v for k,v in c.items()),(c,r)
 for k in ('nodes','capFails','freshnessFails','abundancyFails'):
  c[k]=r[k]
 total.update(c); completed+=1
 print('VERIFIED',low,hi,dict(c))
print('COMPLETE' if completed==len(scopes) else 'PARTIAL',completed,'intervals',scopes[0][0],scopes[-1][1],dict(total))
