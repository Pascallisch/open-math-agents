"""Refine the proved two-exterior interval cover at every relevant small divisor."""
from importlib import util
from pathlib import Path
from fractions import Fraction as F
from math import prod,gcd
from collections import Counter
l=Path(__file__).resolve().parent
s=util.spec_from_file_location('outer',l/'smooth-one-exterior.py');m=util.module_from_spec(s);s.loader.exec_module(m)
PS=m.PRIMES; bodylist=[];totals=set();rows=Counter();examples={}; stats=Counter()
def ref(box,C,fromset):
 U,e,act=box
 if U*37*41<=2*36*40:return
 h=m.value(e);sc=m.sigma_core(e)
 fix=prod(m.sigma_local(p,k) for i,(p,k) in enumerate(zip(PS,e)) if i not in act)
 g=gcd(h,fix);are_squares=all(k%2==0 or j in act for j,k in enumerate(e))
 t=max(fromset)
 bits=1
 for d in range(1,min(h,t+1)):
  if h%d==0:bits|=bits<<d
 leftover={n for n in fromset if not (bits>>n)&1 and n%g==0 and (n%2==0 or are_squares) and (fix%4!=0 or n%4==2)}
 if not leftover:return
 t=max(leftover)
 if any(PS[i]**(e[i]+1)<=t for i in act):
  for child in m.children(*box):ref(child,C,leftover)
  return
 bodylist.append((U,e,act,tuple(sorted(leftover)),fix))
 for T in leftover:
  totals.add(T);rows[T]+=1;examples.setdefault(T,(e,act,int(4/(2-U))))
 stats['unresolved shapes']+=1
def top(box,depth=0):
 U,e,act=box
 if U*37*41<=2*36*40:return
 a=m.uniform_interval(e,act)
 if a is None:
  if depth<10 and act:
   for c in m.children(*box):top(c,depth+1)
  return
 C,holes=a
 if holes:ref(box,C,set(holes))
for box in m.deficient_boxes():top(box)

import sys
assert len(bodylist)==512
if len(sys.argv)>1:
    indexed=[]
    for j,(upper,exponents,active,targets,fixed_sigma) in enumerate(bodylist):
        h=m.value(exponents)
        sigma=m.sigma_core(exponents)
        cap=int(4/(2-upper))
        line=[j,h,sigma,upper.numerator,upper.denominator,fixed_sigma,*exponents,
              sum(1<<i for i in active),sum(1<<t for t in targets)]
        indexed.append((cap,j,line))
    with open(sys.argv[1], 'w') as stream:
        for _,_,line in sorted(indexed):
            print(*line,file=stream)
print('refined low-divisor exponent boxes',len(bodylist))
for target in sorted(totals):
    caps=[int(4/(2-upper)) for upper,_,_,possible,_ in bodylist if target in possible]
    print(target,len(caps),max(caps),sum(caps))
