"""All-height forcing bounds and sharp first-failure consequences."""
from fractions import Fraction as F
from math import isqrt,prod
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
A,B=48,32
P=sorted({n for a in range(1,A+1) for b in range(B+1)
          if (n:=2**a*3**b-1)>1 and pow(2,n-1,n)==1 and (n==23 or n%23)})
R=3*(F(1,2**A)+F(1,3**(B+1)))
cap=lambda test:prod((F(p+1,p) for p in P if test(p)),start=1/(1-R))
allowed=lambda p:p==3 or p%24 in (1,5,7,11)
for label, test, bound in [
 ('square branch',lambda p:p==3 or p%4==1,F(174,100)),
 ('six-square branch omitting 7',lambda p:allowed(p) and p!=7,F(188,100)),
 ('six-square branch omitting 11',lambda p:allowed(p) and p!=11,F(49,25)),
 ('1155 with available primes above 384',lambda p:allowed(p) and (p in (3,5,7,11) or p>384),F(999,500)),
]:
    assert cap(test)<bound
    print(label,'index strictly below',bound)
for p in (5,7,11,13,17,19,23,73):
    assert (pow(-6%p,(p-1)//2,p)==1)==allowed(p)
small=[]
for N in range(3,151,6):
    S=1; q=N
    for p in [p for p in P if p<=150 and all(p%d for d in range(2,isqrt(p)+1))]:
        if q%p==0:q//=p;S*=p+1
    if q==1 and 2*N-S==6:small.append(N)
assert small==[15]
assert 2*1155-4*6*8*12==6
assert F(6,2-F(999,500))==3000 and 1155*384>3000
print('signed deficiency-six 3-divisible classification: 15 and 1155')

D=HERE.parent
orig=json.loads((D/'hundredninetyninth/sole3-small-support-masks.json').read_text())
profiles=json.loads((D/'twohundredth/starter-profiles.json').read_text())['profiles']
smallP=orig['palette']
mins={}
ranks={}
for contains5 in (False,True):
    rows=[(int(m),(g,Delta)) for m,(g,Delta,*_) in profiles.items() if bool(int(m)>>smallP.index(5)&1)==contains5]
    masks=[[p for i,p in enumerate(smallP) if m>>i&1] for m,gD in rows]
    mins[contains5]=min(prod(v) for v in masks)
    ranks[contains5]=min(map(len,masks))
    assert max(gD[1] for m,gD in rows)==(2 if contains5 else 3)
large=(6143,6911,8191,8747,13121,15551,23327)
assert tuple(p for p in range(5001,large[-1]+1,2)
            if p in P and all(p%t for t in range(2,isqrt(p)+1)))==large
K5=mins[True]*prod(large)
Kno5=mins[False]*prod(large)
print('small part minimum H (with 5, without 5)',mins[True],mins[False])
print('small part minimum rank (with 5, without 5)',ranks[True],ranks[False])
C5=F(499,1000);Cno5=F(499,1500)
assert 42*C5/2==F(10479,1000)
assert 42*Cno5/2==F(3493,500)
assert K5*(C5*K5)**11>10**391
print('five-containing bound log lower: 391')
assert mins=={True:55335,False:169184762814837}
assert ranks=={True:5,False:10}
assert Kno5*(Cno5*Kno5)**7>58*10**334
assert K5*(C5*K5)**11>10**391
print('unified sole-three: >5.8e335 and at least 23 distinct input primes')
