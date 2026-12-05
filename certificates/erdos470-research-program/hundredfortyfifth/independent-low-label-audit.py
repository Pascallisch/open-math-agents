from pathlib import Path
from collections import Counter
from math import isqrt
import json
P=Path(__file__).resolve().parent
rows=json.loads((P/'input-low-targets.json').read_text())
remaining={r['core']:set(r['low_exact_targets']) for r in json.loads((P/'remaining-after-exact-filters.json').read_text())}
def fac(n):
 out={}; p=2
 while p*p<=n:
  while n%p==0:out[p]=out.get(p,0)+1;n//=p
  p+=1
 if n>1:out[n]=out.get(n,0)+1
 return out
def sigma(n):
 out=1
 for p,e in fac(n).items():out*=sum(p**j for j in range(e+1))
 return out
def residues(p):return {x*x%p for x in range(1,p)}
def fail(E,k,l):return l!=2 and E%l!=0 and ((-2*E*k)%l not in residues(l))
def prime(n):return n>1 and all(n%d for d in range(2,isqrt(n)+1))
removed={};summary=Counter();moving_debug=[]
for row in rows:
 C=row['core'];corefac=fac(C);oldodd=[p for p,e in corefac.items() if e%2];outputs=list(fac(sigma(C)))
 for E in row['low_exact_targets']:
  reason=None
  if E%2 and not oldodd and any(fail(E,1,l) for l in outputs):reason='odd'
  elif E%4==0 and len(oldodd)==1 and any(fail(E,oldodd[0],l) for l in outputs):reason='fixed_kernel'
  elif C==2025 and E==1792:
   candidates=[];bad=[]
   for r in range(row['Q'],row['R']+1):
    if not prime(r) or C%r==0 or r%4!=1 or any(fail(E,r,l) for l in outputs):continue
    newout=list(fac(r+1)); local=[l for l in newout if fail(E,r,l)]
    if local:continue
    candidates.append(r)
    # From ℓ|σ(N): ℓ|E iff ℓ|N. The core is unitary and all tail primes lie in [Q,R].
    obstruction=None
    for l in newout:
     if l==2: continue
     if E%l!=0 and C%l==0: obstruction=l; break
     if E%l==0 and C%l!=0 and not (row['Q']<=l<=row['R'] and prime(l)): obstruction=l; break
    if obstruction is None:bad.append(r)
    else:moving_debug.append((r,obstruction))
   assert candidates==[1789,2749,3049,3121] and not bad
   reason='moving'
  if reason:
   removed.setdefault(C,set()).add(E);summary[reason]+=1
for row in rows:
 expected=set(row['low_exact_targets'])-remaining.get(row['core'],set())
 assert removed.get(row['core'],set())==expected,(row['core'],sorted(removed.get(row['core'],set())^expected))
assert summary=={'odd':38,'fixed_kernel':33,'moving':1}
print('Independent exclusions',dict(summary),'total',sum(summary.values()))
print('Moving 2025/1792: surviving local candidates and impossible output divisors:',moving_debug)
print('Every reconstructed removed label matches the independent receipt.')
