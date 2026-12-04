"""Independent exact replay using global max-index certificates and deletion remainders."""
from math import prod
from fractions import Fraction as F
from collections import Counter
from check_three_free_hyperperfect_support import maximum, conflict, pool

B=2825
threshold=F(3,2)
assert F(B+1,B)**57 < threshold
for count in range(1,56):
    assert maximum(count)[0]*F(B+1,B)**(57-count)<threshold
singletons=56
_,greedy,*_=maximum(singletons)
forced=tuple(p for p in greedy if maximum(singletons,(p,))[0]*F(B+1,B)<=threshold)
options=tuple(p for p in pool if p<=B and p not in forced and all(not conflict(p,s) for s in forced))
need=singletons-len(forced)
fac=[F(p+1,p) for p in options]
optimistic={(i,j):prod(fac[i:i+j]) for i in range(len(options)) for j in range(need+1)}
target=threshold/F(B+1,B)
counts=Counter()
def search(i,j,a,sa,selected):
    if j==0:
        counts['saturated support']+=1
        d=3*a-2*sa
        if d<=0:return
        counts['deficient support']+=1
        q,r=divmod(3*a,d)
        if r==0 or q<=B or q%6!=1:return
        counts['terminal base range/residue']+=1
        if (d+1)%r:return
        block=(d+1)//r
        counts['integer geometric target']+=1
        term=1
        e=1
        while term<block:
            term=term*q+1
            e+=1
        assert term!=block or e<2 or e%3!=1
        return
    if i+j>len(options) or F(sa,a)*optimistic[i,j]<=target:return
    p=options[i]
    if not any(conflict(p,t) for t in selected):
        search(i+1,j-1,a*p,sa*(p+1),selected+(p,))
    search(i+1,j,a,sa,selected)
search(0,need,prod(forced),prod(p+1 for p in forced),())
print('forced',len(forced),*forced)
print('optional',len(options),'choose',need)
print('counts',dict(counts))
