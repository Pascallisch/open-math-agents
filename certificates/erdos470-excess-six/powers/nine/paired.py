"""Independently exclude specified nine-prime cofactor prefixes using the two existing traversals."""
from collections import Counter
from math import gcd,isqrt,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from search import unknown
from audit import exponents,fixed

def next_candidates(ps):
    M=prod(ps);S=prod(x+1 for x in ps)
    r=9-len(ps);p=ps[-1]+2
    choices=[]
    while 3*S*(p+1)**r>4*M*p**r:
        if (p%3==1 or p%9==5) and all(p%j for j in range(2,isqrt(p)+1)) and gcd(M*p,S*(p+1))==1 and S*(p+1)%9:
            choices.append(p)
        p+=2
    return choices

def both(ps):
    m=prod(ps);s=prod(p+1 for p in ps);left=9-len(ps);last=ps[-1];a=2;X=9
    free=Counter();unknown(m,s,last,left,free)
    assert free['integral last']==free['integral pairs']==0
    cap=exponents(m,s,last,left)
    fixed_stats=Counter()
    while X<=cap:
        if gcd(m,((3*X-1)//2)*s)==1:fixed(X*m,((3*X-1)//2)*s,last,left,fixed_stats)
        X*=3;a+=1
    nodes=lambda c:sum(v for k,v in c.items() if isinstance(k,tuple))
    print('prefix',*ps,'free nodes',nodes(free),'X cap',cap,'largest a revisited',a-1,'separate fixed nodes',nodes(fixed_stats),
          'direct',fixed_stats['direct tests'],'product discriminants',fixed_stats['product tests'],flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    thirds=next_candidates((7,19))
    fourths=next_candidates((7,19,23))
    assert thirds==[23,31,43,59,61,67] and fourths==[31,43,61,67,73,79]
    print('third primes after 7,19',thirds,'fourth primes after 7,19,23',fourths,flush=True)
    both((7,23))
    for third in thirds[1:]:both((7,19,third))
    for fourth in fourths[1:]:both((7,19,23,fourth))
