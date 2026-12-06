"""Recheck Duet's two windows, using only common-gcd factors and local powers."""
from pathlib import Path
from math import gcd,prod
from collections import defaultdict
from itertools import combinations
import re
from sympy import primerange,factorint,isprime,integer_nthroot
P=list(primerange(3,15992))
PS=set(P)
rows=Path(__file__).with_name('window-inputs-gmp.out').read_text().splitlines()
squares=[]; pure=[]
for row in rows:
 kind,*vals=row.split()
 a=tuple(map(int,vals))
 if kind=='pure':pure.append(a)
 else:
  assert kind=='square'
  squares.append(a)
assert len(pure)==len({v for v,_,_ in pure})==487 and len(squares)==20
assert all(e==1 for *_,e in squares)
reported=(Path(__file__).with_name('incoming')/'duet'/'sq.out').read_text()
tuples=set()
for q,x,A,B,e in re.findall(r'  q=(\d+) p=(\d+)  l_i=R_q\(p\)=(\d+)  l_j=(\d+)\^(\d+) ',reported):
 tuples.add((int(x),int(q),int(A),int(B),int(e)))
assert len(tuples)==18 and tuples=={t for t in squares if t[1]<=7}
assert {(x,q,len(str(B)),e) for x,q,A,B,e in squares if q>7}=={(787,11,319,1),(6247,11,418,1)}

def factors(n):
 d=factorint(n)
 assert prod(p**a for p,a in d.items())==n
 assert all(p<(1<<64) and isprime(p) for p in d)
 return {p for p in d if p>2}
# Candidate order must divide gcd of decremented outputs, independently of
# computing a full multiplicative order in either residue field.
qpartner=[]
for x,q,A,B,e in squares:
 g=gcd(A-1,B-1)
 ds=factors(g)
 for m in ds:
  for b in P:
   if b!=x and b%A!=1 and b%B!=1 and pow(b,m,A)==1 and pow(b,m,B)==1:
    qpartner.append((x,q,A,B,b,m))
purepartners=[]
for x,q,A,B,e in squares:
 for m in primerange(3,B.bit_length()+1):
  b=integer_nthroot(B,m-1)[0]
  if b!=x and b in PS and (pow(b,m)-1)//(b-1)==B:purepartners.append((x,q,b,m))
assert not qpartner and not purepartners
print('square window',len(squares),'dual partners',qpartner,'pure partners',purepartners)
# Every possible shared order of an output must divide one of its
# pair-gcds. Pair labels are preserved when intersecting the buckets.
G={}; shared=defaultdict(set)
for i,j in combinations(range(len(pure)),2):
 A,a,_=pure[i];B,b,_=pure[j]
 if a==b:continue
 g=gcd(A-1,B-1)
 if g not in G:G[g]=factors(g)
 shared[i].update(G[g]);shared[j].update(G[g])
assert max(G)==107733990 and len(G)==1738
bucket=defaultdict(list)
for i,mons in shared.items():
 A,a,_=pure[i]
 for m in mons:
  for p in P:
   if p!=a and p%A!=1 and pow(p,m,A)==1:
    bucket[p,m].append(i)
hits=[]
for (p,m),inds in bucket.items():
 for i,j in combinations(inds,2):
  if pure[i][1]!=pure[j][1]:hits.append((i,j,p,m))
assert not hits
print('pure window',len(pure),'exact distinct-base gcds',len(G),'max',max(G),
      'local-order buckets',len(bucket),'common dual partners',hits)
