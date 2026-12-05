from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt,prod
from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
data=json.loads((root/'hundredsixtysixth'/'e14-dyadic-supplier-all-classes.json').read_text())
P=(5,7,89,97);floors=(2,4,2,4);target=F(3,2)
def prime(p):return p>1 and all(p%i for i in range(2,isqrt(p)+1))
def idx(p,e):return sum((F(1,p**i) for i in range(e+1)),F(0))
base=prod(idx(p,e) for p,e in zip(P,floors));sat=prod(F(p,p-1) for p in P)
assert sat==F(302155,202752)
def validate(trace,r,rep,q):
 ps=list(P)+([r] if rep else [])+([q] if q is not None else [])
 fl=list(floors)+([3] if rep else [])+([3] if q is not None else [])
 rows={tuple((int(e),bool(f)) for e,f in x['cell']):x for x in trace}
 assert len(rows)==len(trace)
 start=tuple((e,True) for e in fl);seen=set();leaves=[]
 def visit(cell):
  assert cell in rows and cell not in seen;seen.add(cell);row=rows[cell]
  lo=F(1) if rep else F(r+1,r);hi=lo;N=1 if rep else r
  for p,(e,free) in zip(ps,cell):
   lo*=idx(p,e);hi*=F(p,p-1) if free else idx(p,e);N*=p**e
  typ=row['reason']
  if typ=='upper below':assert hi<target;leaves.append(hi)
  elif typ=='already above':assert q is None and lo>target
  elif typ=='true excess too large':assert q is not None and N*(2*lo-3)>7
  elif typ=='fixed exact nonmatch':assert q is not None and not any(f for e,f in cell) and N*(2*lo-3)!=7
  elif typ=='split':
   i=row['axis']; e,free=cell[i];assert free
   step=4 if q is not None and i==len(ps)-1 else 2
   for new in ((e,False),(e+step,True)):
    child=list(cell);child[i]=new;visit(tuple(child))
  else:raise AssertionError(typ)
 visit(start);assert len(seen)==len(rows)
 return max(leaves,default=None)
counts=[]
for part in data:
 o=part['q mod 7'];v=part['q mod 8'];q0=part['min_q'];res=part['residue']
 assert q0>=res and (q0-res)%840==0 and prime(q0) and not any(prime(x) for x in range(res,q0,840))
 assert q0%7==o and q0%8==v and q0%3==q0%5==1
 M=sat*F(q0,q0-1);rmax=target/(target-M)
 expected=[r for r in range(17,int(rmax)+1) if r<rmax and prime(r) and r%8==3*v%8 and r%3==1 and r not in P and all((r+1)%p for p in P) and base*F(r+1,r)<target]
 assert expected==part['r_values']
 prefs={}
 for item in part['prefixes']:
  u=validate(item['trace'],item['r'],item['repeated'],None)
  assert (None if u is None else str(u))==item['upper'];prefs[item['r'],item['repeated']]=u
 assert set(prefs)==set(product(expected,(False,True)))
 expq=set()
 for (r,rep),u in prefs.items():
  if u is None:continue
  cutoff=F(3,1)/(3-2*u)
  for q in range(q0,int(cutoff)+1,840):
   if q<cutoff and prime(q) and q not in (*P,r):expq.add((r,rep,q))
 actual=set()
 for item in part['terminals']:
  key=(item['r'],item['repeated'],item['q']);assert key not in actual;actual.add(key)
  validate(item['trace'],*key[:2],key[2])
 assert actual==expq
 counts.append((len(expected),len(actual),sum(len(x['trace']) for x in part['prefixes']),sum(len(x['trace']) for x in part['terminals'])))
 print(o,v,q0,counts[-1])
assert counts==[(1,2,2,16),(5,12,14,32),(3,3,22,13),(1,10,2,50),(1,4,2,18),(1,2,6,2),(13,30,42,122),(1,9,2,65)]
print('TOTAL',tuple(sum(row[i] for row in counts) for i in range(4)))
