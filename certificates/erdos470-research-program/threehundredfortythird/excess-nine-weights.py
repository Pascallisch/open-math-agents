"""Integer-only local weights for exact excess nine, 3-free square inputs."""
from math import isqrt,prod
from fractions import Fraction
from collections import Counter
import sys
B=int(sys.argv[1]) if len(sys.argv)>1 else 6*10**43
P=int(sys.argv[2]) if len(sys.argv)>2 else 100000
L=10001
def prime(p):return p>=2 and all(p%m for m in range(2,isqrt(p)+1))
P0=[p for p in range(5,L,2) if prime(p)]
split={1,11,17,19}
for r in P0[:160]:
    assert (pow((-2)%r,(r-1)//2,r)==1)==(r%24 in split)
bad=[s for s in P0 if s<=503 and s%24 not in split]
tab={}
for p in (1,5,7,11,13,17,19,23):
    tab[p]=[e for e in range(0,24,2) if sum(pow(p,j,24) for j in range(e+1))%24 in split]
    assert all(e not in tab[p] or (sum(pow(p,j,24) for j in range(e+25))%24 in split) for e in range(0,24,2))
print('exact even-height residue envelopes',tab)
def e_min(r):
    for e in range(2,62,2):
        count=(e+1)%3 if r%3==1 else 1
        assert count==sum(pow(r,i,3) for i in range(e+1))%3
        if e%24 not in tab[r%24]:continue
        literal=all(sum(pow(r,i,s) for i in range(e+1))%s for s in bad)
        modular=all((e+1)%s if r%s==1 else pow(r,e+1,s)!=1 for s in bad)
        assert literal==modular
        if literal:return e
    return 62
W=sorted((p**(e:=e_min(p)),p,e) for p in P0)
assert W[6][0]<L**2
C=prod(w for w,_,_ in W[:7])
I6=prod(Fraction(p,p-1) for p in P0[:6])
k=0;n=1
while n*P**2<=B:n*=P**2;k+=1
assert I6<2*Fraction(P-1,P)**k
print('seven-block weighted floor',C,'first cost profiles',W[:7])
print('many-outside case: B',B,'P',P,'outside cap',k,'optimistic core cap',B//P**4)
assert B<C*P**4
print('exact many-outside shell empty')
