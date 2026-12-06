from fractions import Fraction as Q
from math import prod
from itertools import combinations
from sympy import primerange
from pathlib import Path
src=(Path(__file__).resolve().parents[1]/'existence/elevated-floor-independent/check.py').read_text().split('for v,q in [(3,11)')[0]
exec(src)
C=Q(9999,5000)
TM=sum((Q(1,2**j-2) for j in (13,17,19)),Q(0))+Q(4,3*(2**21-2))
def tail(l,r):
 u=min(l,r)
 return 1/(1-TM-Q(2,3)*Q(u,u-1)*(Q(l,l-1)*Q(r,r-1)-1))
Z=tail(317,19531);B=prod((I(p,1) for p in S),start=Q(1))*Z
bound=C/(C-B*Q(5,4));print('cap',float(bound),flush=True)
count={'witness':0,'deficient':0,'unknown':0};left=[]
for p in primerange(3,int(bound)+1):
 if p==5:continue
 av=[x for x in S if x!=p];mins=[]
 for size in range(len(av)+1):
  for mask in combinations(av,size):
   if any(set(x)<=set(mask) for x in mins):continue
   U=prod((I(x,1) for x in mask),start=Q(1))*Z*Q(5,4)*Q(p,p-1)
   if U<C:continue
   mins.append(mask)
   f={5:6,p:floor(p,317)};f.update({x:1 for x in mask})
   if f.get(3,0)>=3 and f.get(7,0)>=1:
    count['witness']+=1;print('ANCHOR',p,mask,'945',flush=True);continue
   if f.get(3,0)>=1 and f.get(7,0)>=2 and f.get(31,0)>=1:
    count['witness']+=1;print('ANCHOR',p,mask,'71203125',flush=True);continue
   kind,data=witness(f)
   if kind=='direct':count['witness']+=1;print('CERT',p,mask,f,data,flush=True)
   else:count[kind]+=1;left.append((p,mask,f,kind,data));print('OPEN',p,mask,f,kind,data,flush=True)
print('RESULT',count,'left',left,flush=True)
