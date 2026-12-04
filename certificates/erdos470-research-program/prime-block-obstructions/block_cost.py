"""Exact rank and size certificates for the squared base in the large-shift equation."""
from fractions import Fraction
from math import prod
import argparse

def primes_to(n):
    result=[]
    for q in range(2,n+1):
        if all(q%p for p in result if p*p<=q):result.append(q)
    return result

small=primes_to(2000)
bad=[q for q in small if q%7 in (3,5,6)]

def minimal_exponent(q):
    value=1
    for a in range(1,7):
        value=1+q*value
        odd=value//(value&-value)
        if odd%49==0:continue
        if odd%7==0:odd//=7
        if odd%7 not in (1,2,4):continue
        if any(odd%t==0 for t in bad):continue
        return a
    return 7

def index(p):
    return Fraction(3*(2*p*p-p+1),2*(2*p*p+p+2))

def check(v,decimals):
    assert Fraction(2000,1999)**v<=2000
    qlist=[p for p in small if p%15 in (1,2,4,8) and p>5]
    sat=lambda k:Fraction(prod(qlist[:k]),prod(q-1 for q in qlist[:k]))
    assert index(11)>sat(12)
    assert prod(qlist[:13])>10**20
    assert index(10**10)>Fraction(1499999,10**6)>sat(35)
    selected=[]
    for q in qlist:
        cost=q**minimal_exponent(q)
        if q**v>cost*(q-1)**v:
            selected.append((q,cost))
    overhead=Fraction(prod(q for q,c in selected),prod(q-1 for q,c in selected))
    f=Fraction(1499999,10**6)/overhead
    cprod=prod(c for q,c in selected)
    assert cprod*f.numerator**v>(10**decimals)*f.denominator**v
    return len(selected)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('v',type=int);parser.add_argument('decimals',type=int)
    opts=parser.parse_args()
    c=check(opts.v,opts.decimals)
    print('verified m > 10^'+str(opts.decimals),'at v =',opts.v,'with',c,'active costs; at least 36 distinct bases in m')
