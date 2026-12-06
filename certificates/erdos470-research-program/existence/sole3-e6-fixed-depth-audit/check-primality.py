from functools import lru_cache
from math import prod
from pathlib import Path
from collections import Counter
import json,sys
from sympy import isprime
R=Path(__file__).resolve().parents[2]
P=json.loads((R/'hundredninetyninth/sole3-small-support-masks.json').read_text())['palette']
profiles=json.loads((R/'twohundredth/starter-profiles.json').read_text())['profiles']
bases=[]
for m in map(int,profiles):
 ps=[p for i,p in enumerate(P) if m>>i&1]
 if 5 not in ps:bases.append((m,prod(ps),prod(p+1 for p in ps)))
assert len(bases)==272
@lru_cache(None)
def allowed(upper):
 vals=[];a=2
 while a<=upper+1:
  b=a
  while b<=upper+1:
   q=b-1
   if q>5000 and q%2 and isprime(q):vals.append(q)
   b*=3
  a*=2
 return sorted(vals)
def smooth(q):
 if q<=0 or q%2==0:return False
 x=q+1
 for p in (2,3):
  while x%p==0:x//=p
 return x==1

def search(k):
 stats=Counter();hits=[]
 def visit(h,s,lo,left,seq):
  stats[k-left]+=1
  d=2*h-s
  assert d>0
  if left==1:
   q,r=divmod(s-6,d)
   if r==0 and q>lo and smooth(q):hits.append(seq+(q,))
   return
  def possible(x):return s*(x+1)**left>2*h*x**left
  z=lo+1
  while possible(z):z*=2
  a=lo+1;b=z
  while a<b:
   m=(a+b)//2
   if possible(m):a=m+1
   else:b=m
  for q in allowed(a-1):
   if q>lo and d*q>s:visit(h*q,s*(q+1),q,left-1,seq+(q,))
 for m,h,s in bases:visit(h,s,5000,k,())
 print('depth',k,'nodes',sorted(stats.items()),'arithmetic hits',len(hits),'examples',hits[:5],flush=True)
for k in range(1,int(sys.argv[1])+1):search(k)
