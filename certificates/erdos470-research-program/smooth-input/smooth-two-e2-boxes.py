"""Enumerate every coprime deficient core permitting two fresh prime factors."""
from importlib import util
from pathlib import Path
from fractions import Fraction as F
from math import gcd,isqrt,prod
from itertools import count
from collections import Counter
ps=(3,5,7,11,13,17,19,23,29,31)
def boxes():
 def f(h,s,U,e,act,m):
  if s>=2*h or gcd(h,m)>1:return
  blocked=[i for i in act if e[i]==0 and m%ps[i]==0]
  if blocked:
   for i in blocked:U*=F(ps[i]-1,ps[i])
   act=tuple(i for i in act if i not in blocked)
  if U*37*41<=2*36*40:return
  if U<2:yield(h,s,U,e,act,m);return
  pP,j=min((ps[i]**(e[i]+1),i) for i in act);p=ps[j];sig=(pP-1)//(p-1)
  yield from f(h,s,U*F(pP-1,pP),e,tuple(i for i in act if i!=j),m*sig)
  ne=list(e);ne[j]+=1
  yield from f(h*p,s//sig*((p*pP-1)//(p-1)),U,tuple(ne),act,m)
 return sorted(f(1,1,prod(F(p,p-1) for p in ps),(0,)*len(ps),tuple(range(len(ps))),1),key=lambda x:x[2],reverse=True)
if __name__=='__main__':
 import sys
 rows=boxes()
 assert len(rows)==266
 print('coprime deficient boxes',len(rows),'sum of prime ceilings',sum(int(4/(2-r[2])) for r in rows))
 if len(sys.argv)>1:
  with open(sys.argv[1],'w') as f:
   for j,(h,s,U,e,a,m) in enumerate(rows):
    print(j,h,s,U.numerator,U.denominator,m,*e,sum(1<<i for i in a),file=f)
