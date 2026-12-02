"""Enumerate exact bounded cases of a nine-prime squarefree cofactor."""
from itertools import combinations
from math import gcd,isqrt,prod

def prime(p):
    return p>=2 and all(p%i for i in range(2,isqrt(p)+1))

def check(core,omitted,envelope,expected):
    m0=prod(core);s0=prod(p+1 for p in core)
    m8=prod(envelope);s8=prod(p+1 for p in envelope)
    assert 3*s8<4*m8
    bound=(3*s8-1)//(4*m8-3*s8)
    assert bound==expected
    eligible=[p for p in range(core[-1]+1,bound+1) if prime(p) and p not in omitted
              and (p%3==1 or p%9==5) and gcd(m0*p,s0*(p+1))==1]
    count=above=0
    for tail in combinations(eligible,9-len(core)):
        primes=core+tail
        if sum(p%3==2 for p in primes)!=1:continue
        m=prod(primes);s=prod(p+1 for p in primes)
        if gcd(m,s)>1:continue
        count+=1
        gap=3*s-4*m
        if gap<=0:continue
        above+=1
        X,rem=divmod(s+12,gap)
        if rem or X<9:continue
        while X%3==0:X//=3
        assert X!=1,('solution',primes)
    print('prefix',core,'omitted',sorted(omitted),'largest allowed',bound,'compatible sets',count,'above 4/3',above,'solutions',0)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    check((7,23),{31},(7,23,37,43,61,67,79,103),115)
    check((7,23,31),{37},(7,23,31,43,67,73,79,103),161)
    check((7,23,31,37),{43},(7,23,31,37,67,79,103,109),142)
    check((7,19),{23,31},(7,19,43,59,61,67,73,79),171)
