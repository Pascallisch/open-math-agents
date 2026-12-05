#!/usr/bin/env python3
"""Independent small-support partition; certified factor inversions, no SymPy."""
from itertools import combinations,product
from math import isqrt,prod,gcd
from functools import lru_cache
from pathlib import Path
import json
D=Path(__file__).resolve().parent

@lru_cache(maxsize=None)
def prime64(n):
 assert n<2**64
 if n<2:return False
 for p in (2,3,5,7,11,13,17,19,23,29,31,37):
  if n%p==0:return n==p
 d=n-1;s=0
 while d%2==0:d//=2;s+=1
 for a in (2,325,9375,28178,450775,9780504,1795265022):
  if a%n==0:continue
  x=pow(a,d,n)
  if x in (1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return False
 return True

cert=json.loads((D/'rank10-e6-prime-certs.json').read_text())
@lru_cache(maxsize=None)
def proven_prime(n):
 if n<2**64:return prime64(n)
 row=cert[str(n)];fs=row['factors'];W=row['witnesses']
 assert prod(fs)==n-1
 for q in set(fs):
  assert q<n and proven_prime(q)
  a=W[str(q)]
  assert pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//q,n)-1,n)==1
 return True

# Any 3-free E=6 input has all bases 1 mod 3; even the first 10 saturate below 2.
S0=[7,13,19,31,37,43,61,67,73,79]
assert prod(p+1 for p in S0)<2*prod(S0)
lim=400000;sieve=bytearray(b'\1')*(lim+1);sieve[:2]=b'\0\0'
for p in range(2,isqrt(lim)+1):
 if sieve[p]:sieve[p*p:lim+1:p]=bytes(len(sieve[p*p:lim+1:p]))
small_primes=[p for p in range(7,98) if sieve[p]]
exterior_head=[p for p in range(101,200) if sieve[p]]
small=[];hist=[0]*7
for n in range(7):
 for ps in combinations(small_primes,n):
  if any((b+1)%a==0 for i,a in enumerate(ps) for b in ps[i+1:]):continue
  K=3*prod(ps);S=4*prod(p+1 for p in ps)
  if S>=2*K or 6%gcd(K,S):continue
  tail=exterior_head[:9-n]
  if S*prod(p+1 for p in tail)>2*K*prod(tail):small.append(ps);hist[n]+=1
assert len(small)==24 and hist==[0,0,0,0,0,1,23]

tasks=[];nodes=0;maxbound=0

def visit(K,S,lo,t):
 global nodes,maxbound
 nodes+=1;assert S<2*K
 if t==2:
  d=2*K-S;T=S*S+d*(S-6)
  assert d>0 and T>0
  tasks.append((K,S,lo,d,T));return
 low=lo;hi=max(lo+1,102)
 while S*(hi+1)**t>2*K*hi**t:hi*=2
 while low+1<hi:
  mid=(low+hi)//2
  if S*(mid+1)**t>2*K*mid**t:low=mid
  else:hi=mid
 maxbound=max(maxbound,low);assert low<lim, 'extend sieve'
 for p in range(lo+1,low+1):
  if not sieve[p]:continue
  KK=K*p;SS=S*(p+1)
  if SS<2*KK and 6%gcd(KK,SS)==0:visit(KK,SS,p,t-1)
for ps in small:visit(3*prod(ps),4*prod(p+1 for p in ps),97,9-len(ps))
assert len(tasks)==10761 and nodes==10787
print('small-support histogram by extra small primes:',hist)
print('exterior nodes',nodes,'last-pair tasks',len(tasks),'max exterior bound',maxbound)
# Recover the classical positive control without relying on the no-5 branch.
K,S,p,q=105,192,11,383;d=2*K-S;T=S*S+d*(S-6)
assert (d*p-S)*(d*q-S)==T==40212 and S*(p+1)*(q+1)-2*K*p*q==6
print('positive inversion:',K,p,q,'resultant',T,'N',K*p*q)

lines=(D/'rank10-e6-resultant-factors.txt').read_text().splitlines()
assert len(lines)==len(tasks)
ndiv=0;integer_pairs=[];maxbits=0
for (K,S,lo,d,T),line in zip(tasks,lines):
 left,right=line.split(':');assert int(left)==T
 fs=list(map(int,right.split()));assert prod(fs)==T
 assert all(proven_prime(z) for z in fs)
 maxbits=max(maxbits,max(z.bit_length() for z in fs))
 groups=[[z**e for e in range(fs.count(z)+1)] for z in sorted(set(fs))]
 for choice in product(*groups):
  u=prod(choice)
  if u*u>=T:continue
  ndiv+=1
  if (u+S)%d:continue
  p=(u+S)//d
  if p<=lo or p<=97:continue
  v=T//u
  if (v+S)%d:continue
  q=(v+S)//d
  if q<=p:continue
  assert S*(p+1)*(q+1)-2*K*p*q==6
  integer_pairs.append((K,p,q))
assert not integer_pairs and ndiv==558423
assert all(proven_prime(int(n)) for n in cert)
print('divisors checked',ndiv,'integer pairs',len(integer_pairs),'largest factor bits',maxbits)
print('large-prime certificates available',len(cert),'certificate cache',proven_prime.cache_info())
print('Rank-ten branch excluded; all factor components certified.')
