from importlib.util import spec_from_file_location,module_from_spec
from functools import lru_cache
from math import prod,gcd
from collections import Counter
from sympy import factorint, sqrt_mod
from itertools import product
from pathlib import Path
path=Path(__file__).resolve().parent.parent / 'nonexistence/check-all-parity-core-frontier.py'
s=spec_from_file_location('boxes',path);m=module_from_spec(s);s.loader.exec_module(m);P=m.P
@lru_cache(None)
def factors(p,e):return factorint((p**(e+1)-1)//(p-1))
def test(E,ex,on,bits):
 d=prod(p for p,b in zip(P,bits) if b)
 if E%2==0 and d==1:return False
 for p,e,o,b in zip(P,ex,on,bits):
  if not o and e%2!=b:return False
 f={}
 for p,e,o,b in zip(P,ex,on,bits):
  if not o or b:
   for l,k in factors(p, 1 if o else e).items(): f[l]=f.get(l,0)+k
 for l,v in f.items():
  n0=ex[P.index(l)] if l in P else 0
  b=bits[P.index(l)] if l in P else 0
  k=max(0,(n0-b+1)//2)
  M=l**v; A=2*d*l**(2*k); h=gcd(A,M)
  if E%h:return False
  T=M//h
  if T==1:continue
  R=((-E//h)*pow(A//h,-1,T))%T
  roots=sqrt_mod(R,T,all_roots=True)
  if not roots or (l==2 and not any(r%2 for r in roots)):return False
 return True
for E in (6,10,18):
 _,_,boxes=m.cover(E); cand=set(); count=0
 for ex,on in boxes:
  positions=[i for i,e in enumerate(ex) if e]
  for v in product((0,1),repeat=len(positions)):
   bits=[0]*len(P)
   for i,b in zip(positions,v):bits[i]=b
   if test(E,ex,on,bits):
    count+=1;cand.add((tuple(P[i] for i in positions),prod(P[i] for i in positions if bits[i])))
 print(E,'box-kernel survivors',count,'distinct',len(cand),sorted(cand))
# Controls: 2*x²+14 is 0 mod16 at x=1, while 2*x²+6 is not.
assert sqrt_mod((-7)%8,8) is not None
assert sqrt_mod((-3)%8,8) is None
print('2-adic positive and negative controls passed')
# Genuine integer control: 2205=3²·5·7² has σ=4446, E=36 and kernel 5.
ctrl_ex=tuple({3:2,5:1,7:2}.get(p,0) for p in P)
ctrl_b=tuple(int(p==5) for p in P)
ctrl_fixed=(False,)*len(P)
assert test(36,ctrl_ex,ctrl_fixed,ctrl_b)
# Same actual 2205 lies inside a box with a free even 3-axis and free odd 5-axis.
ctrl_free=tuple(p in (3,5) for p in P)
assert test(36,ctrl_ex,ctrl_free,ctrl_b)
wrong=tuple(int(p==3) for p in P)
assert not test(36,ctrl_ex,ctrl_fixed,wrong)
print('real integer control 2205: fixed, mixed parity tails, and mismatch passed')

# Regression control: this real cover box and d=32395 must survive local tests.
ex10=(0,1,6,6,6,2,3,0,6,1)
on10=(False,False,True,True,True,False,False,False,True,False)
b10=tuple(int(32395%p==0) for p in P)
assert test(10,ex10,on10,b10)
print("E10 mixed-tail regression passed")
