"""Independent exact controls for the excess-eight witness and terminal tests."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import prod,gcd,isqrt
from pathlib import Path

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def sigma(n):
    total=0
    for d in range(1,isqrt(n)+1):
        if n%d==0:total+=d+(n//d if d*d!=n else 0)
    return total

def small_sum(n):
    sums={0}
    for d in range(1,min(8,n-1)+1):
        if n%d==0:sums |= {d+x for x in sums if d+x<=8}
    return 8 in sums

def basis():
    for n in range(9,100001,2):
        assert small_sum(n)==(n%7==0 or n%15==0)
    primes=[p for p in range(3,140) if prime(p)]
    for omitted,first_eligible in [({3,7},11),({5,7},5),({3,5,7},27)]:
        eligible=[p for p in primes if p not in omitted]
        produb=lambda bases:prod(Fraction(p,p-1) for p in bases)
        assert produb(eligible[:first_eligible-1])<2<produb(eligible[:first_eligible])
    # Among permitted five-prime supports containing 3, sorted dominance
    # leaves exactly one whose unrestricted abundance upper bound exceeds two.
    first=(3,11,13,17,19)
    assert produb(first)>2 and produb((3,11,13,17,23))<2
    assert [p for p in first if p%12==1]==[13]
    fixedupper=produb(first)
    assert fixedupper*(1-Fraction(1,3**5))<2 and fixedupper*(1-Fraction(1,13**2))<2
    # At exponents (6,2,5,2,2) the excess already greatly exceeds eight.
    exps=(6,2,5,2,2);n=prod(p**a for p,a in zip(first,exps))
    tot=prod(sum(p**i for i in range(a+1)) for p,a in zip(first,exps))
    assert tot-2*n==5497538664636
    print('odd divisibility equivalence verified for',49996,'values > 7; five-support lower-corner excess',tot-2*n)

def terminal():
    hits=[]
    for n,m,q,b in [(56,8,7,1),(368,23,2,4),(836,44,19,1)]:
        assert m*q**b==n and gcd(m,q)==1 and sigma(n)==2*n+8
        s=sigma(m);d=2*m-s
        assert d>0 and s>8
        check=(s-8)//d if b==1 else s//d+1
        assert check==q
        print('positive terminal control',n,m,q,b)
    count=0
    for m in range(1,401):
        s=sigma(m);d=2*m-s
        if d<=0 or s<=8:continue
        for q in [p for p in range(2,102) if prime(p) and gcd(p,m)==1]:
            for a in range(1,7):
                count+=1
                if s*sum(q**i for i in range(a+1))!=2*m*q**a+8:continue
                check=(s-8)//d if a==1 else s//d+1
                assert check==q and (s-8)%q==0
                hits.append((m,q,a))
    assert (8,7,1) in hits and (23,2,4) in hits
    print('direct coprime prime-power extension checks',count,'positive cases',len(hits))

if __name__=='__main__':
    basis();terminal()
