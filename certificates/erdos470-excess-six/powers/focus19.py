"""Determine the exponent of 3 and the fourth of the eight cofactor primes."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bisect import bisect_left
from collections import Counter
from math import gcd,isqrt
import audit
from search import fixed as by_sum
from hybrid import terminal

def cap(m,s,last,left):
    d=4*m-3*s
    if d<0:return (s-1)//(-d)
    assert d>0
    if left==2:
        # 3s(p+1)^2>4mp^2 bounds the first of the final two primes.
        P=(3*s+isqrt(3*s*(3*s+d)))//d
        if P<=last:return 0
        # If Mp exceeds 4/3, X<=s(P+1). Otherwise q<=3s(P+1)
        # since 4Mp-3s(p+1)>=1. In that case X<=sigma(m*p*q)+12.
        return s*(P+1)*(3*s*(P+1)+1)+12
    best=0
    for i in range(bisect_left(audit.primes,last+1),len(audit.primes)):
        q=audit.primes[i]
        if 3*s*(q+1)**left<=4*m*q**left:return best
        if gcd(m*q,s*(q+1))==1 and s*(q+1)%9:
            best=max(best,cap(m*q,s*(q+1),q,left-1))
    raise ArithmeticError('early-prefix sieve ended')

def both(a,m,s,last,left):
    X=3**a
    c=Counter();ind=Counter()
    if gcd(m,s*((3*X-1)//2))==1:
        by_sum(X,m,s,last,left,c)
        audit.fixed(X*m,((3*X-1)//2)*s,last,left,ind)
    return c,ind
def eligible(N,S,last,left):
    start=max(last+1,S//(2*N-S)+1)
    for i in range(bisect_left(audit.primes,start),len(audit.primes)):
        p=audit.primes[i]
        if S*(p+1)**left<=2*N*p**left:return
        if 6%gcd(2*N*p,2**(left-1)*S*(p+1))==0:yield p
    raise ArithmeticError('ordered prime sieve ended')

def verify():
    audit.two=terminal
    m,s=1463,1920
    top=cap(m,s,19,5)
    assert 3**88<=top<3**89
    print('X upper bound',top,'a at most 88',flush=True)
    stats=Counter();other=Counter()
    for a in range(2,89):
        if a==6:continue
        c,ind=both(a,m,s,19,5)
        stats.update(c);other.update(ind)
        print('excluded a',a,flush=True)
    N=729*m; S=1093*s
    qs=list(eligible(N,S,19,5))
    assert qs==[61,67,73,79,103,127,157,163,193,199,211,229,271,277,283]
    for q in qs[1:]:
        c,ind=both(6,m*q,s*(q+1),q,4)
        stats.update(c);other.update(ind)
        print('excluded fourth prime',q,flush=True)
    tail=list(eligible(N*61,S*62,61,4))
    assert (len(tail),min(tail),max(tail))==(2215,23371,93319)
    print('must have a=6 and cofactor prefix 7,11,19,61;',len(tail),'possible next primes between',min(tail),max(tail))
    print('sum-method integral endpoints',stats['integral pairs'],'alternate direct, sum and product checks',
          other['direct tests'],other['sum tests'],other['product tests'])
if __name__=='__main__':
    if not __debug__:raise RuntimeError('require assertions')
    verify()
