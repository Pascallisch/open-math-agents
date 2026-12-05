from fractions import Fraction as F
from itertools import combinations
from collections import Counter
from math import gcd
P=(3,5,7,11,13,17,19,23,29,31)
L=2*F(524308,524309)**2
GOAL=(3,11,13,23,29,31)
MINS=(12,4,6,4,4,4)

def ix(p,e): return F(p**(e+1)-1,(p-1)*p**e)
def rep(ps,exps,T):
 d=[1]
 for p,e in zip(ps,exps):
  old=d[:]; mul=1
  for _ in range(e):
   mul*=p
   if mul>T: break
   d.extend(mul*x for x in old if mul*x<=T)
 bits=1
 for x in d: bits |= bits<<x
 return bool(bits>>T&1)

def prod(fs):
 v=F(1)
 for x in fs:v*=x
 return v

def run(T):
 stats=Counter(); leaves=[]; supports=0
 def visit(ps,lo,free):
  stats['nodes']+=1
  if rep(ps,lo,T):stats['represented']+=1;return
  low=prod(ix(p,e) for p,e in zip(ps,lo))
  if low>=2:stats['abundant']+=1;return
  up=prod(F(p,p-1) if f else ix(p,e) for p,e,f in zip(ps,lo,free))
  if up<=L:stats['too_deficient']+=1;return
  for p,e,f in zip(ps,lo,free):
   if not f:
    sigma=(p**(e+1)-1)//(p-1)
    for z in ps:
     if T%z and sigma%z==0:
      stats['gcd_conflict']+=1;return
  if ps==GOAL and all(x>=m for x,m in zip(lo,MINS)) and not free[1] and lo[1]==4:
   leaves.append((lo,free));stats['goal']+=1;return
  # split earliest free exponent, but first seek restrictive 11 then others
  priority=sorted((i for i,f in enumerate(free) if f and lo[i]<20),key=lambda i:(lo[i],ps[i]!=11,i))
  if not priority:
   leaves.append((ps,lo,free));stats['UNEXPLAINED']+=1;return
  i=priority[0]
  # fix current exponent versus all strictly larger even exponents
  fr=list(free);fr[i]=False;visit(ps,lo,tuple(fr))
  ln=list(lo);ln[i]+=2;visit(ps,tuple(ln),free)
 for mask in range(1<<len(P)):
  ps=tuple(p for i,p in enumerate(P) if mask>>i&1)
  supports+=1
  visit(ps,(2,)*len(ps),(True,)*len(ps))
 print('E',T,'counts',dict(stats),'leaves',len(leaves))
 for x in leaves:print('LEAF',x)
for t in (6,18):run(t)
