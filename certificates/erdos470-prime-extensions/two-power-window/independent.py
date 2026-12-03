"""Independently merge subset-sum intervals and build exact prime tables."""
from itertools import product
from math import gcd,prod

holes = (2,5,6,14,15,18,23,26,42,45,54,126,135)


def add_weight(intervals,w):
    values=sorted(intervals+[(a+w,b+w) for a,b in intervals])
    result=[]
    for a,b in values:
        if result and a<=result[-1][1]+1:
            result[-1]=(result[-1][0],max(result[-1][1],b))
        else:
            result.append((a,b))
    return result


def check(a,b):
    M=3**a*7**b
    ds=sorted(p*q for p,q in product([3**i for i in range(a+1)],[7**j for j in range(b+1)]))
    assert ds.pop()==M
    if (a,b)==(4,2):
        # Direct exhaustive enumeration of all 16,384 subsets, using no interval argument.
        values={0}
        for d in ds:values.update([v+d for v in values])
        missing=set(range(2929))-values
        assert missing==set(holes)|{2928-x for x in holes}
    rows=[(0,0)]
    total=gap=0
    for w in ds:
        gap=max(gap,w-total)
        total+=w;rows=add_weight(rows,w)
    missing=sorted(holes+tuple(total-x for x in holes))
    left=0;expected=[]
    for hole in missing:
        if left<hole:expected.append((left,hole-1))
        left=hole+1
    expected.append((left,total))
    assert rows==expected and gap==3 and 3*(total-271)>=2*M


def sieve(N):
    ok=[True]*(N+1)
    for p in range(2,N+1):
        if ok[p]:
            for k in range(2*p,N+1,p):ok[k]=False
    return [p for p in range(2,N+1) if ok[p]]


def can(E,n):
    reachable={0}
    for d in range(1,E+1):
        if n%d==0:reachable.update([v+d for v in reachable if v+d<=E])
    return E in reachable


def prime_tests():
    ps=sieve(11000)
    actual={}
    for E in holes:
        eligible=[p for p in ps if p not in (2,3,7) and p<=E]
        row=[p for p in eligible if not can(E,3969*p)]
        # One integer contains all admissible prime powers that can contribute here.
        small_multiple=3969
        for p in row:
            c=p
            while c*p<=E:c*=p
            small_multiple*=c
        assert not can(E,small_multiple)
        actual[E]=tuple(row)
    print('independent small rows',actual)
    close={}
    for E in sorted(2928-v for v in holes if v%3==0):
        allowed=[p for p in ps if p>E or E-p in holes]
        # Multiply prime factors on each side of 6897 * product(q/(q-1)) > 7938.
        def passes(k):
            q=allowed[:k]
            return 6897*prod(q)>7938*prod(p-1 for p in q)
        lo,hi=0,len(allowed)
        assert not passes(lo) and passes(hi)
        while hi-lo>1:
            mid=(lo+hi)//2
            if passes(mid):hi=mid
            else:lo=mid
        close[E]=hi
    assert min(close.values())==753
    print('independent ranks by reflected E',close)
    return actual


if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions are required.')
    boxes=set(product(range(4,19),range(2,13)))|{(41,2),(293,3),(11,26),(4,80)}
    for a,b in sorted(boxes):check(a,b)
    print('direct interval comparisons',len(boxes),'including exponents (293,3) and (4,80)')
    result=prime_tests()
    assert tuple(result.values())==((),(),(),(),(13,),(13,),(17,),(11,),(19,37),(19,31,43),(31,),(103,),(109,))
