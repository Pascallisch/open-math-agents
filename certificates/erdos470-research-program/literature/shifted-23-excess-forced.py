"""Exact rational all-height forced-prime and semiperfection certificates."""
from fractions import Fraction
from itertools import combinations

A,B=48,32
S=[]
for a in range(1,A+1):
    for b in range(B+1):
        v=(1<<a)*3**b-1
        if v>=5 and pow(2,v-1,v)==1:S.append(v)
U=min(1<<(A+1),2*3**(B+1))
R=Fraction(U,U-1)*(Fraction(3,2**(A+1))+Fraction(2**A-1,2**(A+1)*3**B))
assert len(S)==152 and R<1

def bound(excluded, allow_three=True):
    result=Fraction(4,3) if allow_three else Fraction(1)
    for x in S:
        if x not in excluded:result*=Fraction(x+1,x)
    return result/(1-R)

assert bound(set()) < Fraction(5,2)
assert bound(set(),False)<2
cases=[(30,5,[7,11,17,23],[7,23]),(42,7,[5,11],[33,5,3,1])]
for excess,forbidden,forced,witness in cases:
    assert excess%forbidden==0 and forbidden>3
    for q in forced:assert bound({forbidden,q})<2
    core=3
    for q in forced:core*=q
    assert sum(witness)==excess and len(set(witness))==len(witness)
    assert all(core%d==0 and d<=excess for d in witness)
    # E=(I(N)-2)N<N/2 from global bound, hence all d<=E are proper.
    print('E',excess,'forbidden',forbidden,'forced core',core,'witness',witness,'verified')
