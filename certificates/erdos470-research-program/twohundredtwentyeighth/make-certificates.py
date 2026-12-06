"""Construct polynomial identities. The separate verifier does not import this file."""
from itertools import product,combinations,permutations
from functools import lru_cache
import json
from pathlib import Path

def padd(a,b):
 c=[0]*max(len(a),len(b))
 for i,t in enumerate(a): c[i]+=t
 for i,t in enumerate(b): c[i]+=t
 while len(c)>1 and c[-1]==0:c.pop()
 return tuple(c)
def ps(a,n): return tuple(x*n for x in a)
def pmul(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b): c[i+j]+=x*y
 return tuple(c)
def sig(a,e):
 return (1-a,1) if e==1 else (1-a+a*a,1-2*a,1)
def sq(a,e):
 return (-a,1) if e==1 else (a*a,-2*a,1)
def excess(a,E):
 x,y=(-6,2),(0,-2)
 for ai,ei in zip(a,E): x=pmul(x,sig(ai,ei));y=pmul(y,sq(ai,ei));
 return padd(x,y)
def table(a,E):
 maxd=sum(E);rows=[[] for _ in range(maxd+1)];option=[[] for _ in range(maxd+1)]
 for m in product(*(range(x+1) for x in E)):
  d=sum(m);p=(1,)
  for ai,mi in zip(a,m):
   for _ in range(mi):p=pmul(p,(-ai,1))
  rows[d].append((m,p))
  if d<maxd:option[d+1].append((m,(0,)+p))
 for R in (rows,option):
  for rr in R:rr.sort(key=lambda a:a[1][::-1]);
 return rows,option

def solve(P,a,E):
 rows,opts=table(a,E)
 @lru_cache(None)
 def rec(c):
  k=len(c)-1;v=c[-1]
  if k==0:return [] if v==0 else [('r',(0,0,0),v)] if v==1 or v>=6 else None
  if v<0:return None
  if 0<v<6:
   for comb in combinations([('r',*z) for z in rows[k]]+[('h',*z) for z in opts[k]],v):
    rem=c
    for ty,m,p in comb: rem=padd(rem,ps(p,-1))
    ok=rec(rem)
    if ok is not None:return [(ty,m,1) for ty,m,p in comb]+ok
   return None
  # Try concentrated leading weight, and one/two surrounding unit coins.
  for hi,(m,p) in enumerate(rows[k]):
   allother=[('r',*z) for i,z in enumerate(rows[k]) if i!=hi]+[('h',*z) for z in opts[k]]
   for s in range(min(2,v-6)+1):
    for C in combinations(allother,s):
     rem=padd(c,ps(p,-(v-s)))
     for ty,t,b in C:rem=padd(rem,ps(b,-1))
     ok=rec(rem)
     if ok is not None:return [('r',m,v-s)]+[(ty,t,1) for ty,t,b in C]+ok
  return None
 return rec(P)
A=16
records=[];MX=0
for a in combinations(range(4-2*A,A+1,2),3):
 if sum(a)<4:continue
 for E in ((1,1,1),) if sum(a)>=6 else sorted(set(permutations((2,2,1)))):
  P=excess(a,E)
  assert P[-1]>0
  result=solve(P,a,E)
  assert result is not None,(a,E,P)
  MX=max(MX,max(cnt for ty,row,cnt in result))
  records.append(dict(offsets=a,exponents=E,certificate=result))
assert len(records)==394 and MX==6578546
Path(__file__).with_name('polynomial-certificates.json').write_text(
    '['+',\n'.join(json.dumps(row,separators=(',',':')) for row in records)+']\n')
print(len(records),'polynomial certificates; maximum coefficient',MX)
