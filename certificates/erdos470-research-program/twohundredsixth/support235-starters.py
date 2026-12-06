"""Exact all-height tail bound and finite starter masks for sigma support {2,3,5}."""
from fractions import Fraction as F
from math import isqrt,prod
from pathlib import Path
import json,sys

Q=int(sys.argv[1]) if len(sys.argv)>1 else 97
DIR=Path(__file__).resolve().parent
A,B,C=28,18,14
err=F(15,4)*(F(1,2**A)+F(1,3**(B+1))+F(1,5**(C+1)))
def prime(p):
 return p>1 and all(p%d for d in range(2,isqrt(p)+1))
def smooth(n):
 for p in [2,3,5]:
  while n%p==0:n//=p
 return n==1
def screen(p):
 return p in (3,5,7) or p>7 and all(pow(b,p-1,p)==1 for b in (2,3,5,7)) and all(p%q or p==q for q in (11,13,17,19,23,29,31,37,41,43,47))
finite={2**a*3**b*5**c-1 for a in range(1,A+1) for b in range(B+1) for c in range(C+1)}
P=sorted(p for p in range(3,Q+1,2) if prime(p) and smooth(p+1))
assert all(p in finite and screen(p) for p in P)
Tail=prod((F(p+1,p) for p in sorted(finite) if p>Q and screen(p)),start=F(1))/(1-err)
gcd_floor=next(F(i,1000) for i in range(1001,1400) if Tail<F(i,1000))
print('cap',Q,'palette',P,'tail strictly below',gcd_floor,'true necessary starter index strictly above',2/gcd_floor,flush=True)

def choices(p):
 return (0,1,3) if p in (3,7) else (0,1)
def sig(p,e):return (p**(e+1)-1)//(p-1)
opts=[[ (e,p**e,sig(p,e)) for e in choices(p)] for p in P]
suffix=[F(1)]*(len(P)+1)
for i in range(len(P)-1,-1,-1):
 e,pe,t=opts[i][-1]
 suffix[i]=suffix[i+1]*F(t,pe)
Ntail,Dtail=Tail.numerator,Tail.denominator
limits=[(int((R*Tail).numerator),int((R*Tail).denominator)) for R in suffix]

def divisors(es):
 ds=[1]
 for p,e in zip(P,es):
  if e:ds=[a*p**j for a in ds for j in range(e+1)]
 return sorted(ds)

def greedy(ds,E,skip=None):
 r=E; out=[]
 for p in reversed(ds):
  if p!=skip and p<=r:r-=p;out.append(p)
  if not r:return out

def bitset_prefix(ds,E):
 # Keep the exact capped bitset only if it is modest.
 budget=min(E,2**17)
 B=1;hist=[]
 for d in ds:
  if d>budget:break
  hist.append((B,d))
  B=(B|(B<<d))&((1<<(budget+1))-1)
  if (B>>budget)&1 and E==budget:
   r=E;out=[]
   for old,q in reversed(hist):
    if r and not (old>>r)&1:r-=q;out.append(q)
   assert r==0
   return out

def hybrid(ds,E):
 # Greedy until a target is small enough for literal prefix bitset.
 bs=1;old=[]; cap=min(E,4096)
 cut=next((i for i,x in enumerate(ds) if x>cap),len(ds))
 for d in ds[:cut]:
  old.append((bs,d));bs=(bs|(bs<<d))&((1<<(cap+1))-1)
 if not bs:return
 # Try deterministic omit-none and each of the first dead greedy choices.
 def run(skip):
  r=E;out=[]
  for d in reversed(ds[cut:]):
   if d!=skip and d<=r:out.append(d);r-=d
  if r>cap or not (bs>>r)&1:return
  for prior,d in reversed(old):
   if r and not (prior>>r)&1:r-=d;out.append(d)
  assert r==0
  return out
 a=run(None)
 if a is not None:return a
 for d in reversed(ds[cut:]):
  if d<=E:
   a=run(d)
   if a is not None:return a

certs=[];survivors=[];bad=[];deferred=0;visited=0
def walk(i,V,S,es):
 global visited,deferred
 visited+=1
 E=S-2*V
 if E>=0:
  if E==0:
   certs.append({'N':V,'sigma':S,'E':E,'coins':[],'exponents':es});return
  ds=[d for d in divisors(es) if d<=E and d<V]
  w=greedy(ds,E) or hybrid(ds,E) or bitset_prefix(ds,E)
  if w is None:bad.append((V,E,es));return
  assert len(w)==len(set(w)) and all(V%d==0 and 0<d<V for d in w) and sum(w)==E
  certs.append({'N':V,'sigma':S,'E':E,'coins':w,'exponents':es});return
 u,v=limits[i]
 if S*u<=2*V*v:
  deferred+=1;return
 if i==len(P):
  survivors.append((V,S,es));return
 for e,p,sg in opts[i]:
  walk(i+1,V*p,S*sg,es+[e])
walk(0,1,1,[])
print('visited',visited,'pruned',deferred,'explicit semiperfect ancestor certificates',len(certs),'unresolved abundant cores',len(bad),'deficient candidate starters',len(survivors),flush=True)
print('unresolved leading',bad[:10],flush=True)
if survivors:
 print('surviving group counts', {str(h):sum(e[0]==h for _,_,e in survivors) for h in choices(3)},flush=True)
 print('surviving cube-7 count',sum(e[P.index(7)]==3 for _,_,e in survivors),flush=True)
(DIR/f'starter235-{Q}.json').write_text(json.dumps(dict(cutoff=Q,palette=P,tail_bound_sup=str(gcd_floor),certificates=certs,remaining_deficient=survivors,unresolved_abundant=bad),separators=(',',':'))+'\n')
