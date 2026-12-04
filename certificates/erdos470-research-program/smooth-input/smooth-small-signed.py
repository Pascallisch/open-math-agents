"""Enumerate all |sigma(n)-2n| <= T on a deficient 31-smooth core and one fresh prime."""
from importlib import util
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from itertools import count
import sys
l=Path(__file__).resolve().parent
s=util.spec_from_file_location('outer',l/'smooth-one-exterior.py');m=util.module_from_spec(s);s.loader.exec_module(m)
T=int(sys.argv[1]) if len(sys.argv)>1 else 124;res=[];stats=Counter()
def f(box):
 U,e,act=box;H=m.value(e);S=m.sigma_core(e);d=2*H-S
 stats['nodes']+=1
 Q=(2+F(T,H))/(2-U);hi=(Q.numerator-1)//Q.denominator;lo=max(37,(S-T+d-1)//d)
 if lo>hi:return
 def ambiguous(q):
  if not m.prime(q):return False
  assert U*q != 2*(q-1)
  for b in count(1):
    X=q**b;Z=(q*X-1)//(q-1);E=S*Z-2*H*X;upper=U*Z-2*X
    if E>T:return False
    if upper*H< -T:
        if U*q<2*(q-1):return False
        continue
    if not act:
        if -T<=E<=T:res.append((H*X,E,H,q,b))
    else:return True
 if not act or hi-lo<=11:
  if not act:
   for q in range(lo,hi+1):ambiguous(q)
   return
  if not any(ambiguous(q) for q in range(lo,hi+1)):return
 assert act
 for child in m.children(*box):f(child)
for j,row in enumerate(m.deficient_boxes()):
 f(row)
 if j%200==0:print(j,stats,len(res),flush=True)
print('FINAL',stats,len(res),flush=True)
for r in sorted(res):print(*r)
