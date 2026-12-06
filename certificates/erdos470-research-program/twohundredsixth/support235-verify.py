"""Independent exhaustive check of nondeficient 151-smooth starters."""
from pathlib import Path
from itertools import product
from math import isqrt,prod
import json,gzip
Pth=Path(__file__).resolve().with_name('starter235-151.json.gz')
db=json.loads(gzip.decompress(Pth.read_bytes()))
assert db['cutoff']==151
def smooth_235(x):
 for q in (2,3,5):
  while x%q==0:x//=q
 return x==1
P=[q for q in range(3,152,2) if smooth_235(q+1) and all(q%v for v in range(2,isqrt(q)+1))]
assert db['palette']==P and len(P)==18 and not db['unresolved_abundant']
C={}
def nt_data(e):
 n=prod(p**a for p,a in zip(P,e))
 s=prod(sum(p**j for j in range(a+1)) for p,a in zip(P,e))
 return n,s
for c in db['certificates']:
 e=tuple(c['exponents'])
 N,S=nt_data(e)
 E=S-2*N
 W=c['coins']
 assert (N,S,E)==(c['N'],c['sigma'],c['E']) and E>=0 and e not in C
 assert sum(W)==E and len(W)==len(set(W)) and all(1<=w<N and N%w==0 for w in W)
 C[e]=N
assert len(C)==8274
n_total=nondef=perfect=0
for e in product(*[(0,1,3) if p in (3,7) else (0,1) for p in P]):
 n_total+=1
 N,S=nt_data(e)
 if S<2*N:continue
 nondef+=1
 perfect+=S==2*N
 assert any(e[:j] in C for j in range(1,len(e)+1)),e
assert n_total==589824
seen=set()
for N,S,e in db['remaining_deficient']:
 t=tuple(e)
 assert t not in seen and (N,S)==nt_data(t)
 assert 529*S>1000*N and S<2*N and not any(t[:j] in C for j in range(1,len(t)+1))
 seen.add(t)
assert len(seen)==56412
print('all exponent vectors',n_total,'nondeficient',nondef,'perfect',perfect)
print('every nondeficient vector has a certified semiperfect prefix;',len(C),'coin certificates independently verified')
print('deficient catalogue integrity',len(seen),'exact ratio floor > 1000/529')
