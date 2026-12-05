#!/usr/bin/env python3
"""Target-specific forced support and exact minimal-exponent overshoot."""
import hashlib,json
from math import prod,isqrt
from pathlib import Path
from sympy import primerange,factorint,divisors
path=Path(__file__).with_name('forced-shell-input-1303.json')
raw=path.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='70e8f2010c10f6f7c02c2252cac0417ff08ace76b6a150a99baffd757bd4a3bc'
rows=json.loads(raw)
assert len(rows)==31 and sum(len(r['low_exact_targets']) for r in rows)==1303
results=[];sets=0
for row in rows:
 C=int(row['core']);D=[int(d) for d in divisors(C)];S=sum(D);Y=1
 for d in D:Y|=Y<<d
 pool=[int(p) for p in primerange(row['Q'],row['R']+1) if C%p]
 fac=list(map(int,factorint(C)));pcache={};fcache={}
 for E in row['low_exact_targets']:
  P=tuple(p for p in pool if p>E or not ((Y>>(E-p))&1))
  if P not in pcache:
   U=prod(P);V=prod(p-1 for p in P)
   forced=tuple(p for p in P if S*U*(p-1)<=2*C*V*p)
   pcache[P]=(S*U<=2*C*V,forced)
  noab,forced=pcache[P]
  assert not noab
  bad=tuple(l for l in fac if E%l)
  assert not any(S%l==0 for l in bad)
  assert not (E%2 and isqrt(C)**2!=C)
  key=(forced,bad,E%2)
  if key not in fcache:
   B=1;G=1
   for p in forced:
    e=0;f=1;v=1
    while True:
     e+=1;v*=p;f+=v
     if (E%2==0 or e%2==0) and all(f%l for l in bad):break
     assert e<200
    B*=v;G*=f
   fcache[key]=S*G-2*C*B
  if fcache[key]>E:
   assert len(forced)==len(P)
   results.append((C,E,len(pool),len(P),len(forced),bad,E%2,len(str(fcache[key]-E))))
 sets+=len(pcache)
expect=[(693,6),(2025,1824),(2025,1827),(2025,1828),(2025,1834),(2025,1838),(2025,1842),(2475,7614),(2805,2442)]
assert [(r[0],r[1]) for r in results]==expect
print('rows',len(rows),'labels',1303,'distinct allowed supports',sets,'closed',len(results))
for r in results:print('core,target,pool,allowed,forced,zero-output primes,odd target,margin digits:',r)
