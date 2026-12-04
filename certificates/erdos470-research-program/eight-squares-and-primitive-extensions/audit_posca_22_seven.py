"""Distinct-prime saturation at the first four bases; explicit last-three quotient census."""

import json
from bisect import bisect_left,bisect_right
from functools import lru_cache
from math import gcd,prod

from sympy import factorint,isprime,nextprime,primerange
from audit_posca_22 import limits
from audit_posca_22_completion import standard_primes


@lru_cache(maxsize=None)
def output_factors(q):
    return tuple(factorint(q*q+q+1))


def next_prefixes(K,L,k,prefix,A,B):
    r=k-len(prefix)
    lo,hi=limits(A,B,prefix[-1] if prefix else 22,r)
    if hi<lo:
        return []
    choices=[]
    p=int(nextprime(lo-1))
    beyond=0
    while beyond<r-1 or p<=hi:
        F=p*p+p+1
        if A%p and gcd(B,F)==1 and all(l==2 or pow(-L,(l-1)//2,l)==1 for l in output_factors(p)):
            choices.append(p)
            beyond+=int(p>hi)
        p=int(nextprime(p))
    good=[]
    for j,p in enumerate(choices):
        if p>hi:
            break
        future=choices[j:j+r]
        assert len(future)==r
        if A*prod(z*z+z+1 for z in future)>B*prod(z*z for z in future):
            good.append((prefix+(p,),A*(p*p+p+1),B*p*p))
    return good


def solve(K,L,k):
    current=[((),K,L)]
    tree=[]
    # The last three positions use the interval bounds, one mod-3 condition
    # on the first of them, and the terminal quotient identity.
    for depth in range(k-3):
        following=[]
        for prefix,A,B in current:
            children=next_prefixes(K,L,k,prefix,A,B)
            tree.append([prefix,[p[-1] for p,a,b in children]])
            following.extend(children)
        current=following
    intervals=[]
    first_primes=0
    max_first=0
    for prefix,A,B in current:
        lo,hi=limits(A,B,prefix[-1] if prefix else 22,3)
        for p in primerange(lo,hi+1):
            if L%3==0 and p%3==1:
                continue
            first_primes+=1
            max_first=max(max_first,p)
            a=A*(p*p+p+1)
            b=B*p*p
            x,y=limits(a,b,p,2)
            if x<=y:
                intervals.append((prefix+(p,),a,b,x,y))
    upper=max((i[-1] for i in intervals),default=2)
    primes=standard_primes(upper)
    terminal_count=0
    max_quotient=0
    hits=[]
    largest=[]
    for prefix,a,b,lo,hi in intervals:
        if hi==upper:
            largest.append([list(prefix),lo,hi])
        for p in primes[bisect_left(primes,lo):bisect_right(primes,hi)]:
            terminal_count+=1
            A=a*(p*p+p+1)
            d=b*p*p-A
            if d<=0:
                continue
            q=A//d+1
            max_quotient=max(max_quotient,q)
            if q>p and q*(d*q-A)==A-1:
                coords=prefix+(p,q)
                assert K*prod(z*z+z+1 for z in coords)-L*prod(z*z for z in coords)==1
                hits.append([list(coords),bool(isprime(q))])
    return dict(k=k,K=K,L=L,prefix_tree=tree,last_three_prefixes=len(current),
                first_of_last_three_primes=first_primes,first_of_last_three_maximum=max_first,
                penultimate_intervals=len(intervals),terminal_quotient_tests=terminal_count,
                max_penultimate_endpoint=upper,largest_intervals=largest,
                max_floor_quotient_plus_one=max_quotient,integer_finals=hits)


def planted(qs):
    X=prod(p*p+p+1 for p in qs)
    Y=prod(p*p for p in qs)
    assert gcd(X,Y)==1
    K=pow(X,-1,Y)
    L=(K*X-1)//Y
    row=solve(K,L,len(qs))
    assert [list(qs),True] in row["integer_finals"]
    return row


if __name__=="__main__":
    genuine={}
    for c in (2,6):
        K=142*sum(11**j for j in range(c+1))
        L=1875*11**(c-1)
        row=solve(K,L,7)
        assert not row["integer_finals"]
        genuine[c]=row
    controls=[planted((23,29,31,37,41,43)),planted((23,29,31,37,41,43,53))]
    print(json.dumps(dict(genuine=genuine,positive_controls=controls),separators=(",",":")))
