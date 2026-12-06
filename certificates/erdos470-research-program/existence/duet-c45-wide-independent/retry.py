from pathlib import Path
from math import gcd,isqrt,prod
from collections import Counter
from functools import lru_cache
from itertools import product
import sympy as sy
import ast,subprocess,time,sys
R=[ast.literal_eval(x[len('UNRESOLVED '):]) for x in Path('receipt.out').read_text().splitlines() if x.startswith('UNRESOLVED (')]
assert len(R)==19 and all(x[2]=='factor-timeout' for x in R)
rows=[('T',x[0],x[1],6) for x in R]
# Deterministic Miller–Rabin on unsigned 64-bit inputs (seven standard bases).
def prime64(n):
 if n<2:return False
 for p in (2,3,5,7,11,13,17,19,23,29,31,37):
  if n%p==0:return n==p
 d=n-1;r=0
 while d%2==0:r+=1;d//=2
 for a in (2,325,9375,28178,450775,9780504,1795265022):
  a%=n
  if not a:continue
  x=pow(a,d,n)
  if x in (1,n-1):continue
  for _ in range(r-1):
   x=x*x%n
   if x==n-1:break
  else:return False
 return True
@lru_cache(None)
def rawfactor(n):
 try:
  o=subprocess.run(['/usr/bin/factor',str(n)],capture_output=True,text=True,timeout=3.0,check=True).stdout
  f=list(map(int,o.split(':',1)[1].split()))
  assert prod(f)==n
  return tuple(f)
 except (subprocess.TimeoutExpired,ValueError):return None
@lru_cache(None)
def proveprime(n):
 if n<2**64:return prime64(n)
 if not sy.isprime(n):return False
 fs=rawfactor(n-1)
 if fs is None:return None
 for p in set(fs):
  v=proveprime(p)
  if v is not True:return None
 # Full factorization of n-1 plus a Lucas witness proves n prime.
 for a in range(2,80):
  if pow(a,n-1,n)==1 and all(gcd(pow(a,(n-1)//p,n)-1,n)==1 for p in set(fs)):return True
 return None
counts=Counter();unresolved=[];found=[];start=time.monotonic()
for i,(_,m,p,E) in enumerate(rows):
 if time.monotonic()-start>48:
  unresolved.extend((z[1],z[2],'unvisited') for z in rows[i:]);break
 S=int(sy.divisor_sigma(m*m));d=2*m*m-S;A=S*(p+1);c=d*p-S;g=gcd(A,c)
 assert E==6 and d>0 and c>0 and m%p and prime64(p)
 if 6%g:counts['gcd_eliminated']+=1;continue
 a=A//g;b=c//g;T=a*a+b*(a-6//g)
 assert g*g*T==A*A+c*(A-6) and T>0
 fs=rawfactor(T)
 if fs is None:unresolved.append((m,p,'factor-timeout',T));continue
 verdict=[proveprime(q) for q in set(fs)]
 if any(x is not True for x in verdict):unresolved.append((m,p,'factor-certification',T,fs));continue
 counts['certified_factor_windows']+=1
 exps=Counter(fs);items=list(exps.items());factors=[1]
 for q,e in items:factors=[v*q**j for v in factors for j in range(e+1)]
 assert prod(q**e for q,e in items)==T
 cand=0
 for u in factors:
  if u*u>=T or (u+a)%b:continue
  q=(u+a)//b;v=T//u
  if (v+a)%b:continue
  r=(v+a)//b
  if not (p<q<r) or m%q==0 or m%r==0:continue
  cand+=1
  if q<2**64 and not prime64(q):continue
  if r<2**64 and not prime64(r):continue
  Q=proveprime(q);R=proveprime(r)
  if Q is True and R is True:
   assert (b*q-a)*(b*r-a)==T
   found.append((m,p,q,r))
  elif Q is None or R is None:unresolved.append((m,p,'terminal-certification',q,r))
 counts['candidate_pairs']+=cand
 if time.monotonic()-start>48:
  unresolved.append(('global-time-limit','next-row',i+1));break
else:counts['all_rows_visited']=1
print('counts',dict(counts),'unresolved',len(unresolved),'solutions',found,'elapsed',round(time.monotonic()-start,2))
for row in unresolved:print('UNRESOLVED',row)
