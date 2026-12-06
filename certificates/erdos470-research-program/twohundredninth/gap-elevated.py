"""Exact comparison for elevated small Mersenne cases, with literal core checks."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import runpy
z=runpy.run_path(str(Path(__file__).resolve().parents[1]/'twohundredeighth/two-output-cores.py'))
prime,rep,base,S,floor_it,E,witness,overlay,anchor=[z[n] for n in ('prime','rep','base','S','floor_it','E','witness','overlay','anchor')]
C=F(15999,8000)
TM=sum((F(1,2**j-2) for j in (13,17,19)),F(0))+F(4,3*(2**21-2))
def tail(L,R):
 u=min(L,R)
 return 1/(1-TM-F(2,3)*F(u,u-1)*(F(L,L-1)*F(R,R-1)-1))
assert rep(-3,11)==67*661 and rep(3,11)==23*3851
assert rep(-127,5)%11==rep(127,7)%7==rep(127,11)%23==0
for v,qv in ((3,13),(7,7),(31,5),(127,13)):
 L,R=rep(-v,qv),rep(v,qv)
 B=base(S)*overlay(v)*tail(L,R)
 u=B*F(5,4)
 if v==3:
  u=max(u*F(7,8),B*F(11,10))
 if v==7:
  assert u*F(11,10)*F(3,4)<C
  u=max(u*F(31,32),B*F(9,8))
 assert u<C
 pb=C/(C-u)
 ps=[p for p in range(3,int(pb)+1,2) if p!=v and prime(p)]
 num=0
 for p,q in combinations(ps,2):
  rem=sorted(set(S)-{v,p,q});masks=[]
  for k in range(len(rem)+1):
   for s in combinations(rem,k):
    if any(set(t)<=set(s) for t in masks):continue
    u0=base(s)*F(v,v-1)*tail(L,R)*F(p,p-1)*F(q,q-1)
    if u0<=C:continue
    masks.append(s)
    f=[(p,floor_it(p,L)),(q,floor_it(q,L)),(v,2*qv-1)]+[(t,1) for t in s]
    w=witness(anchor(f) or f)
    d=dict(f)
    assert all(d.get(r,0)>=e for r,e in anchor(f) or f)
    print('witness',v,p,q,s,w);num+=1
 print('elevation',v,'floor length',qv,'base ceiling',float(pb),'witnesses',num)
assert base(S)*overlay(3)*tail(547,1093)*F(353,352)**2<C
assert z['check_exact_3_13']()
print('separate 3^13 order check passed')
B=base(S)*tail(317,331)
assert B*overlay(3)<C
assert B*overlay(31)*F(5,4)<C
assert B*overlay(3)*F(11,10)<C and B*overlay(7)*F(9,8)<C
assert B*overlay(3)*F(5,4)*F(7,8)<C
assert B*overlay(7)*F(5,4)*F(3,4)<C and B*overlay(7)*F(5,4)*F(31,32)<C
print('zero/one even comparisons passed after old anchors')
assert base(S)/(1-z['TM']-F(317,316**2))*F(5,4)*F(100003,100002)<F(1989,1000)
for p in range(9974,10000):
 assert not prime(p)
for p in range(15992,16000):
 assert not prime(p)
print('one/no output and endpoint comparisons passed')
