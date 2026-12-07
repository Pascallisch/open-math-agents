#!/usr/bin/env python3
"""Thing 2: literal physical checks for the AE-T3 folded coefficient test."""
from math import prod

def divisors(K):
    return [d for d in range(1,K+1) if K%d==0]

def sums(D):
    A={0:()}
    for d in D:
        old=A.copy()
        for s,w in old.items():
            A.setdefault(s+d,w+(d,))
    return A

def longest(A):
    A=sorted(A)
    run=best=0
    prev=None
    for n in A:
        run=run+1 if prev is not None and n==prev+1 else 1
        best=max(best,run)
        prev=n
    return best

def control(K,x,y,h,expected,U,chosen,folded_only):
    N=prod([3,5,7,19,23])
    assert N==45885 and sum(divisors(N))-2*N==390
    assert all(sum(divisors(N//p))<2*(N//p) for p in [3,5,7,19,23])
    e=390; W=x+y
    assert K*x*y*h==N
    D=divisors(K)
    A=sums(D)
    assert len(A)<sum(D)+1
    Cs={k:{(e-h*k-j)//W for j in A if e-h*k-j>0 and (e-h*k-j)%W==0} for k in A}
    Cs={k:s for k,s in Cs.items() if s}
    assert Cs==expected
    C={c for s in Cs.values() for c in s if c<=U}
    Dcut=[d for d in D if d<=U]
    B=sums(Dcut); Q=sum(Dcut)
    G=max(d-sum(Dcut[:i]) for i,d in enumerate(Dcut))
    GB=max(v-u for u,v in zip(sorted(B),sorted(B)[1:]))
    assert Q>U and G==GB
    Cfold=C|{Q-b for b in C}
    assert max(map(longest,Cs.values()))<G<=longest(Cfold)
    assert (longest(C)<G)==folded_only
    b,k,j=chosen
    assert b in Cs[k] and b in B and b<=U
    coins=tuple(d*x for d in B[b])+tuple(d*y for d in B[b])+tuple(d*h for d in A[k])+A[j]
    assert len(coins)==len(set(coins)) and sum(coins)==390 and all(1<=d<N and N%d==0 for d in coins)
    print('K',K,'C=',sorted(C),'Cfold=',sorted(Cfold),'Q,G=',(Q,G),'coins',sorted(coins))

control(15,19,23,7,{1:{9},5:{8},19:{6},23:{5}},6,(6,19,5),False)
control(35,19,23,3,{0:{9},6:{8},42:{6},48:{5}},9,(5,48,36),True)
