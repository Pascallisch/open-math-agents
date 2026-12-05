from fractions import Fraction
from math import isqrt,prod,gcd
import json,sys

def prime(x):return x>1 and all(x%d for d in range(2,isqrt(x)+1))
P=[p for p in range(3,10000,2) if prime(p)]

def search(rank,t,mode,find=False):
 nodes=0;leaves=0;maxbound=0;found=[]
 def rec(s,idx,I,left):
  nonlocal nodes,leaves,maxbound
  nodes+=1;r=rank-len(s)
  if I>2:
   found.append(s)
   if find:return True
   raise RuntimeError("unexcluded saturated support "+str(s))
  if r==0:leaves+=1;return False
  # Deliberately ignore future conflicts and use a larger relaxation.
  for j in range(idx,len(P)):
   if len(P)-j<r:raise RuntimeError('prime ceiling')
   vals=P[j:j+r]
   B=I*prod((Fraction(p+1,p) for p in vals),start=Fraction(1))
   B*=prod((Fraction(p*p,p*p-1) for p in vals[:min(left,r)]),start=Fraction(1))
   if B<=2:leaves+=1;return False
   p=P[j];maxbound=max(maxbound,p)
   conflict=any((p+1)%x==0 for x,_ in s)
   # p+1 divides sigma(p^a) when a is 1 or any odd positive exponent.
   if not conflict and rec(s+[(p,0)],j+1,I*Fraction(p+1,p),left):return True
   if left and (mode=='any' or not conflict):
    if rec(s+[(p,1)],j+1,I*Fraction(p,p-1),left-1):return True
  raise RuntimeError('prime ceiling')
 rec([],0,Fraction(1),t)
 return dict(rank=rank,repeats=t,mode=mode,nodes=nodes,closed_leaves=leaves,max_generated_prime=maxbound,relaxed_solutions=found)
for t in (1,2):
 for mode,rank in [('any',{1:4,2:2}[t]),('odd',{1:8,2:6}[t])]:
  print(json.dumps(search(rank,t,mode)))
  print(json.dumps(search(rank+1,t,mode,True)))
