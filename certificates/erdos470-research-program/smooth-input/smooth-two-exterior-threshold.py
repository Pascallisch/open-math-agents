"""Check every potentially abundant two-exterior box and its normalized width."""
from importlib import util
from pathlib import Path
from fractions import Fraction as F
from math import gcd
from collections import Counter
l=Path(__file__).resolve().parent
s=util.spec_from_file_location('outer',l/'smooth-one-exterior.py');m=util.module_from_spec(s);s.loader.exec_module(m)
out=[];opaque=[]
def f(box,depth=0):
 U,e,act=box
 # For two fresh primes, saturated by 37,41 (all small cones not earlier removed!).
 if U*F(37,36)*F(41,40)<=2:return
 a=m.uniform_interval(e,act)
 if a is None:
  if depth>=10 or not act:opaque.append((box,depth));return
  for child in m.children(*box):f(child,depth+1)
  return
 C,holes=a;_,r=m.proper_interval(e);hits=[i for i in range(C+1) if r>>i&1];D=max((y-x for x,y in zip(hits,hits[1:])),default=1)
 h=m.value(e);S=m.sigma_core(e);beta=F(S-h-2*C+1,h)
 out.append((F(4*D,beta),C,D,box))
for row in m.deficient_boxes():f(row)
print('interval boxes',len(out),'uncovered boxes',len(opaque),'max possible exceptional signed deficiency',float(max(out)[0]),'fringe',max(c for _,c,_,_ in out),flush=True)
assert len(out)==1659 and len(opaque)==1 and m.value(opaque[0][0][1])==315 and not opaque[0][0][2]
assert max(out)[0]<38 and max(c for _,c,_,_ in out)==123
print('top',[(int(t),c,d,b[1:]) for t,c,d,b in sorted(out,reverse=True)[:5]])
print('opaque',opaque[:10])
