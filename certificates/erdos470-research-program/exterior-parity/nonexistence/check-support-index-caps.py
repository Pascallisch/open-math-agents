from fractions import Fraction as F
from collections import defaultdict
import importlib.util
f='/workspace/work/erdos470/reviews/full-20261203/research-race/nonexistence/check-all-parity-core-frontier.py';sp=importlib.util.spec_from_file_location('core',f);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
P=m.P;p=524309;A=2-F(2,p)
union=defaultdict(list)
for E in (6,10,18):
 _,_,boxes=m.cover(E)
 for es,on in boxes:
  R=F(1)
  for r,e,a in zip(P,es,on):
   if a:R*=F(r,r-1)
   else:R*=F(r**(e+1)-1,(r-1)*r**e)
  support=tuple(r for r,e in zip(P,es) if e)
  union[support].append((R,E,es,on))
for sup,rows in sorted(union.items()):
 R,E,es,on=max(rows)
 if R<A:
  Q=A/(A-R); q=(Q.numerator-1)//Q.denominator
  print(sup,'boxes',len(rows),'qcap',q,'R',R,'source E',E)
 else:print(sup,'boxes',len(rows),'POLE','2-R',2-R,'source E',E)
