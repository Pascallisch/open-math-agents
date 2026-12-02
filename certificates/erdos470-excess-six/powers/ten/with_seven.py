"""Exclude ten-prime cofactors beginning with 7 and omitting both 11 and 19."""
from collections import Counter
from itertools import combinations
from math import gcd,isqrt,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
import search
from audit import exponents,fixed

def bounded():
    envelope=(7,31,37,43,47,67,79,103,109)
    m9=prod(envelope);s9=prod(p+1 for p in envelope)
    assert 3*s9<4*m9 and (3*s9-1)//(4*m9-3*s9)==181
    primes=[p for p in range(31,182,2) if all(p%j for j in range(2,isqrt(p)+1))
            and (p%3==1 or p%9==2) and (p+1)%7]
    count=above=0
    for other in combinations(primes,9):
        if sum(p%3==2 for p in other)!=1:continue
        m=7*prod(other);s=8*prod(p+1 for p in other)
        if gcd(m,s)!=1:continue
        count+=1;d=3*s-4*m
        if d<=0:continue
        above+=1;x,rem=divmod(s+12,d)
        if rem or x<9:continue
        while x%3==0:x//=3
        assert x!=1,('witness',other)
    print('all of 11,19,29 absent; largest possible prime 181; compatible sets',count,'above 4/3',above,'solutions',0)
    maximum=(7,29,37,43,61,67,79,103,109,127)
    assert 3*prod(p+1 for p in maximum)<4*prod(maximum)

def paired(m,s,last,left):
    first=Counter();other=Counter()
    previous=search.cprimes
    def allowed(*args):
        return (p for p in previous(*args) if p%3==1 or p%9==2)
    search.cprimes=allowed
    try:search.unknown(m,s,last,left,first)
    finally:search.cprimes=previous
    assert first['integral last']==first['integral pairs']==0
    cap=exponents(m,s,last,left)
    a=2;x=9
    while x<=cap:
        if gcd(m,(3*x-1)//2*s)==1:fixed(x*m,(3*x-1)//2*s,last,left,other)
        a+=1;x*=3
    nodes=lambda c:sum(v for k,v in c.items() if isinstance(k,tuple))
    print('cofactor prefix product',m,'next prime above',last,'remaining',left,'free nodes',nodes(first),
          'X cap',cap,'maximum exponent',a-1,'independent fixed nodes',nodes(other),'integral completions',0)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    bounded()
    paired(7,8,29,9)
    paired(7*29,8*30,29,8)
    for second,keep in ((19,{29}),(11,{19,31,37,61})):
        m=7*second;s=8*(second+1);thirds=[];p=second+2
        while 3*s*(p+1)**8>4*m*p**8:
            if (p%3==1 or p%9==2) and all(p%j for j in range(2,isqrt(p)+1)) and gcd(m*p,s*(p+1))==1 and s*(p+1)%9:
                thirds.append(p)
            p+=2
        print('second prime',second,'initial third-prime choices',thirds)
        for p in thirds:
            if p not in keep:paired(m*p,s*(p+1),p,7)
