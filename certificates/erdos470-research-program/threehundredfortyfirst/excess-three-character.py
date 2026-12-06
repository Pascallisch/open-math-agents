"""Exact allowable local residue profiles and rank/weight floors."""
from math import isqrt,prod
from fractions import Fraction
from collections import Counter

# Character of the odd output primes in Q(sqrt(-6)).
spl={1,5,7,11}
P24=(1,5,7,11,13,17,19,23)
def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
for r in range(5,1000):
    if prime(r):assert (pow((-6)%r,(r-1)//2,r)==1)==(r%24 in spl)

def sigma(p,e,m):return sum(pow(p,j,m) for j in range(e+1))%m
rows={}
for p in P24:
    ee=[]
    for e in range(0,24,2):
        x=(1+((e//2)*(1+p)))%8
        y=(e+1)%3 if p%3==1 else 1
        z=next(k for k in range(24) if k%8==x and k%3==y)
        assert z==sigma(p,e,24)==sigma(p,e+24,24)
        if z in spl:ee.append(e)
    rows[p]=ee
print('Even heights mod24 by input residue mod24:',rows)

limit=10001
small=[p for p in range(5,limit,2) if prime(p)]
bad=[r for r in small if r<=503 and r%24 not in spl]
def lower(r):
    for e in range(2,62,2):
        if e%24 not in rows[r%24]:continue
        ok=all((e+1)%s!=0 if r%s==1 else pow(r,e+1,s)!=1 for s in bad)
        assert ok==all(sigma(r,e,s) for s in bad)
        if ok:return e
    return 62
data=sorted((r**(e:=lower(r)),r,e) for r in small)

def floor_rank(q):
    i=Fraction(1)
    for j,r in enumerate(small,1):
        i*=Fraction(r,r-1)
        if i>q:return j,r
    assert False
rank,pmax=floor_rank(Fraction(2))
dom,dmax=floor_rank(Fraction(144,73))
assert data[max(rank,dom)-1][0]<limit*limit
f0=prod(w for w,_,_ in data[:rank])
f1=prod(w for w,_,_ in data[:dom])
mark=sorted((r**e,r,e) for r in small if r%3==1 for e in range(4,62,6)
            if e%24 in rows[r%24] and all(sigma(r,e,s) for s in bad))
assert mark[0][0]<limit**4 and mark[0][0]<13**64
# All unknown/omitted marked heights >=64, and every marked prime >=7.
assert mark[0][0]<7**64
f0m=mark[0][0]*prod(w for w,_,_ in data[:rank-1])
print('rank floor',rank,'last optimistic base',pmax)
print('minimum marked control',mark[0])
print('general lower floor N',max(f0,f0m),'digits',len(str(max(f0,f0m))))
print('dominant cofactor needs',dom,'bases; last optimistic base',dmax)
print('dominant cofactor lower floor',f1,'digits',len(str(f1)))
print('dominant N lower floor',f1*f1,'digits',len(str(f1*f1)))
print('least ordinary costs height counts',dict(sorted(Counter(e for _,_,e in data[:rank]).items())),
      'last scanned needed base',max(r for _,r,_ in data[:rank]))
print('bad primes',len(bad),'cost scan endpoint',limit)
