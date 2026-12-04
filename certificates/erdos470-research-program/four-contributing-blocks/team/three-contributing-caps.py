import json
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
M=F(67108864,42303065)
def cap(p,m):
 if p>=13:
  return M*F(m*m,m*m-1)*F(p,p-1)
 t=json.load(open('single-ordinary-'+str(p)+'.json'));bases=t['primes'];masks=[r['exponents'] for r in t['certificates']]
 caps=[]
 for i,q in enumerate(bases):
  ee={z[i]-1 for z in masks if z[i]>0}
  if q not in (m,p):
   ee={k for k in ee if k<=1}|{1}
   caps.append(sorted(ee))
  else:caps.append(sorted(ee)+[None])
 best=F(0)
 for v in product(*caps):
  if any(all(x is None or x>=a for x,a in zip(v,w)) for w in masks):continue
  val=prod(F(q,q-1) if e is None else F(q**(e+1)-1,(q-1)*q**e) for q,e in zip(bases,v))
  best=max(best,val)
 return best*F(t['tail_upper'])
for m in (3,7,31,127):
 for p in ((5,11,13,17) if m==3 else (5,)):
  a=cap(p,m)
  print(m,p,a,float(a), 2/(2-a),int(2/(2-a)),flush=True)
