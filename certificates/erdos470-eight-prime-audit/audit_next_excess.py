"""Independent E=2334,2346 replay using pair-product bounds for the final two primes."""
from bisect import bisect_right, bisect_left
from collections import Counter
from math import gcd, isqrt, prod
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from audit_eleven_2310_products import sieve

PRIMES = sieve(1_000_000)
SIZE = 10**28

def two(z, a, prev, e, counts):
    b = 385*z
    d = b-a
    p = max(prev+1, a//d+1)
    end = (a+isqrt(a*b-d*e))//d
    g = gcd(4*a,b)
    if e%g: return
    mod = 4*a//g
    T0 = -pow(b//g,-1,mod)*(e//g)%mod
    floor_size = (SIZE-1)//(1155*z)+1
    # Along the hyperbola T=pq decreases when q>=p. Handle any points
    # immediately above the vertical asymptote by testing the first coordinate.
    while p<=end:
        num = p*(a*(p+1)-e)
        den = d*p-a
        cap = num//den
        start = floor_size+(T0-floor_size)%mod
        if cap < start:return
        if (cap-start)//mod < 30:
            for T in range(start,cap+1,mod):
                pair_sum,rem=divmod(d*T+e,a)
                assert rem==0
                pair_sum-=1
                disc=pair_sum*pair_sum-4*T
                if disc>0 and isqrt(disc)**2==disc and (pair_sum-isqrt(disc))%2==0:
                    x=(pair_sum-isqrt(disc))//2
                    assert not p<=x<=end, (z,x,pair_sum-x)
                counts['discriminants']+=1
            return
        q,rem=divmod(a*(p+1)-e,den)
        assert rem or q<=p or p*q<floor_size,(z,p,q)
        p+=1
        counts['direct']+=1

def visit(z,a,prev,left,e,st):
    b=385*z
    assert a<b
    st[left]+=1
    if left==2:
        two(z,a,prev,e,st)
        return
    lower=max(prev+1, a//(b-a)+1)
    start=bisect_left(PRIMES,lower)
    def candidates():
        for j in range(start,len(PRIMES)):
            p=PRIMES[j]
            if not e%gcd(b*p,a*(p+1)):
                yield p
        raise AssertionError('prime table ended')
    it=candidates()
    mins=[next(it) for _ in range(left)]
    # Use the Fang floor in place of the congruence sieve of the primary
    # search. No modular test of the product of three or more future primes.
    K,J=prod(mins[:-1]),prod(p+1 for p in mins[:-1])
    H=b*K-a*J
    if H>0 and 1155*z*K*(a*J-e)<SIZE*H:return
    for p in candidates():
        if a*(p+1)**left <= b*p**left:return
        visit(z*p,a*(p+1),p,left-1,e,st)

def test(E):
    e=E//6
    # A prime q<=E appearing in u must leave E-q unrepresented by the 16
    # divisors of 1155. This only tests the single proper divisor q.
    D=[d for d in range(1,1156) if 1155%d==0]
    sums={0}
    for d in D:sums |= {x+d for x in sums}
    low=[p for p in PRIMES[bisect_left(PRIMES,389):bisect_right(PRIMES,E)]
         if E-p not in sums and e%gcd(385*p,384*(p+1))==0]
    assert low=={2334:[1181],2346:[1193]}[E]
    st=Counter()
    p,=low
    visit(p,384*(p+1),E,6,e,st)
    print(E,dict(st),flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for E in (2334,2346):test(E)
