from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import runpy
z=runpy.run_path(str(Path(__file__).resolve().parents[1]/'twohundredeighth/two-output-cores.py'))
prime,rep,S,tail,erel,base,E,floor_it=[z[k] for k in ('prime','rep','S','tail','overlay','base','E','floor_it')]
C=F(99999,50000)
for v,qv in [(3,13),(7,7),(31,5),(127,5)]:
 L,R=rep(-v,qv),rep(v,qv);MM=base(S)*tail(L,R)*erel(v);U=MM*F(5,4)
 if v==3: U=max(U*F(7,8),MM*F(11,10))
 if v==7: U=max(U*F(31,32),MM*F(9,8))
 assert U<C;bound=C/(C-U);Ps=[p for p in range(3,int(bound)+2,2) if p!=v and prime(p)];mx=(F(0),None);cnt=0;bad=[]
 for p,q in combinations(Ps,2):
  S0=set(S)-{p,q,v}
  for m in range(1<<len(S0)):
   ss=[x for i,x in enumerate(sorted(S0)) if m>>i&1]; fs=[(p,floor_it(p,L)),(q,floor_it(q,L)),(v,2*qv-1)]+[(t,1) for t in ss]
   cap=base(ss)*F(v,v-1)*tail(L,R)*F(p,p-1)*F(q,q-1)
   if E(fs)>=0:continue
   cnt+=1
   if cap>mx[0]:mx=(cap,(p,q,ss,fs))
   if cap>=C:bad.append((p,q,ss,fs,float(cap)))
 print(v,qv,'bound',float(bound),'survivors',cnt,'max',float(mx[0]),mx[1],'bad',len(bad));print('top bad',bad[:5])
