from fractions import Fraction as F
from itertools import product
from sympy import divisors, divisor_sigma
from math import prod
base=906465;P=[5,7,89,97];res=[]
for p in P:
 others=[x for x in P if x!=p];m0=3*prod(others);I0=F(int(divisor_sigma(m0)),m0)
 K=((p+1)*I0-p-F(183,m0))/p**2
 R=K.denominator//K.numerator
 caps=[]
 for q in others:
  e=1
  while q**(e+1)<=R:e+=1
  caps.append(e)
 count=0;maxs=F(0)
 for es in product(*(range(1,c+1) for c in caps)):
  n=3*prod(q**e for q,e in zip(others,es));dv=[int(x) for x in divisors(n)];S=sum(dv);prev=0
  for v in dv[:-1]:
   gap=F(v-prev,n)
   if gap>maxs:maxs=gap
   assert p*p*(v-prev)<=p*(S-n)+S-183
   prev+=v
  count+=1
 Y=base*p;D=2*Y-int(divisor_sigma(Y)); rank=(D*(Y-D-183))//(4*Y)+1
 res.append((p,R,caps,count,D,rank))
print(res);assert [x[3] for x in res]==[1,1,4,4];assert [x[-1] for x in res]==[73319,140805,2304719,2512480]
