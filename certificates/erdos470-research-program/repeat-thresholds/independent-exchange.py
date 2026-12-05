#!/usr/bin/env python3
from math import isqrt
lim=350000
sieve=bytearray(b'\1')*(lim+1);sieve[:2]=b'\0\0'
for p in range(2,isqrt(lim)+1):
 if sieve[p]:sieve[p*p:lim+1:p]=bytes(len(sieve[p*p:lim+1:p]))
primes=[p for p in range(7,lim+1) if sieve[p]]
pairs=[];used=set()
for bigger in (p for p in primes if p%3==1 and p<=200000):
 if bigger in used:continue
 x=bigger+1;factors=[]
 for p in range(2,isqrt(x)+1):
  if x%p==0:
   factors.append(p)
   while x%p==0:x//=p
  if p*p>x:break
 if x>1:factors.append(x)
 candidates=[r for r in factors if r>=7 and r%3==1 and r<bigger and r not in used]
 if candidates:
  r=min(candidates);pairs.append((r,bigger));used.update((r,bigger))
assert len(pairs)==1421 and len(used)==2842
assert all(sieve[r] and sieve[z] and (z+1)%r==0 and r<z and r%3==z%3==1 for r,z in pairs)
forbidden={z for r,z in pairs};allowed=[p for p in primes if p%3==1 and p not in forbidden]; aset=set(allowed)
extra=[p for p in primes if p not in aset]
assert extra[:4]==[11,13,17,23]
rows=[]
for t in range(5):
 merged=sorted(allowed+extra[:t]);num=den=1
 for k,p in enumerate(merged,1):
  oldnum,oldden=num,den;num*=p;den*=p-1
  if num>2*den:
   assert oldnum<=2*oldden;break
 rows.append((t,k,p))
assert rows==[(0,6157,160141),(1,658,13831),(2,142,2521),(3,53,769),(4,31,349)]
print('regenerated distinct pairs:',len(pairs),'outside-list first primes:',extra[:4])
print('t, least k, last prime:',rows)
print('All exact saturated-product thresholds verified.')
# An actual semiperfect control exercises both types of unrestricted charge.
from math import prod,gcd
P=[7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73]
N=prod(P);S=prod(p+1 for p in P);E=S-2*N; G=gcd(N,E)
x=S;v=0
while x%3==0:v+=1;x//=3
active=[(r,z) for r,z in pairs if r in P and z in P]
assert active==[(7,13),(19,37),(31,61)] and all(G%r==0 for r,z in active)
odd2=[p for p in P if p%3==2]
assert len(odd2)==9 and v==13 and len(odd2)<=v
transformed=set(P)
for r,z in pairs:
 if z in transformed and r not in transformed:
  transformed.remove(z);transformed.add(r)
assert len(transformed)==len(P)
outside=[p for p in transformed if p not in aset]
charge=sum(G%r==0 for r,z in pairs)
assert len(outside)<=v+charge
omitted=[19121915774295316502639119,332677289873797469171129,3779318770755936875753,6889511376417120493,871615697304737,23420072851,1004531,481,7,1]
assert E==sum(omitted) and len(set(omitted))==len(omitted) and all(N%x==0 and x<N for x in omitted)
print('actual control: v3 sigma',v,'odd 2-mod-3 bases',len(odd2),'active matched conflicts',active,'outside-L after exchange',len(outside),'charged gcd endpoints',charge)
