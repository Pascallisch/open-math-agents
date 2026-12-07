#!/usr/bin/env python3
"""Reproduce two selected primitive inputs and three same-E packet witnesses."""
from itertools import combinations

def sigma(factors):
    out=1
    for p,e in factors.items():out*=sum(p**i for i in range(e+1))
    return out

def check_primitive(factors, N, E):
    assert N==__import__('math').prod(p**e for p,e in factors.items())
    assert sigma(factors)-2*N==E>0
    for p in factors:
        smaller=factors.copy(); smaller[p]-=1
        assert sigma(smaller)<2*(N//p)

def divisors(factors):
    out=[1]
    for p,e in factors.items():out=[x*p**i for x in out for i in range(e+1)]
    return sorted(out)

def witness(N,E,K,exteriors,pair,mixed,B,H,U):
    raw=divisors(K)
    for subset in (B,H,U): assert len(set(subset))==len(subset) and all(d in raw for d in subset)
    x,y=pair
    actual=[x*d for d in B]+[y*d for d in B]+[mixed*d for d in H]+list(U)
    assert len(actual)==len(set(actual)) and sum(actual)==E
    assert all(0<v<N and N%v==0 for v in actual)
    print('N',N,'E',E,'pair',pair,'mixed',mixed,'reserve coins',len(H),'divisors',len(actual))

check_primitive({3:2,5:1,7:1,23:1},7245,486)
check_primitive({3:2,5:2,17:1,19:1,37:1},2688975,135090)
witness(7245,486,{3:2},(5,7,23),(5,23),35,[3,9],[1,3],[1,9])
witness(2688975,135090,{3:2,5:2},(17,19,37),(17,37),323,[3,5,9,15,25,45,75,225],[5,45,75,225],[3,5,9,15,75,225])
witness(2688975,135090,{3:2,5:2},(17,19,37),(17,19),323,[3,5,9,45,225],[15,25,45,75,225],[1,3,5,9,15,25,45,75,225])
for E,F,h,T,largest in [(135090,54,323,403,[225,75,45]),(135090,36,323,403,[225,75,45,25])]:
    R=(1+F+h)*T-E; lower=(E-(1+F)*T+h-1)//h
    assert lower>T-R//h-1 and sum(largest)<lower
    print('F',F,'reflected deficit',R,'reserve coefficient at least',lower,'largest smaller packet sum',sum(largest))
