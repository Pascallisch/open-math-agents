"""Exact, cap-free minimal-rank exclusion for 416*sigma(V)-465*V=7."""
from fractions import Fraction as Q
from functools import cache
from math import gcd, isqrt, prod

TARGET = Q(465, 416)


def prime(x):
    return x >= 2 and all(x % d for d in range(2, isqrt(x)+1))


@cache
def p(i):
    if i == 0:
        return 43
    r = p(i-1)+2
    while not prime(r):
        r += 2
    return r


def sat(q):
    return Q(q,q-1)


def support(i, r, idx, out):
    if not r:
        assert idx > TARGET
        yield out
        return
    while idx*prod(sat(p(j)) for j in range(i,i+r)) > TARGET:
        q = p(i)
        yield from support(i+1, r-1, idx*sat(q), out+(q,))
        i += 1


assert not list(support(0,5,Q(1),()))
supports = list(support(0,6,Q(1),()))
assert len(supports) == 3


for primes in supports:
    seen = set()
    hits = []
    stats = [0,0,0,0]  # saturation failures, closed error nodes, leaves, maximum search b

    def powers(es, U=1, sigU=1):
        if es in seen:
            return
        seen.add(es)
        empty = [(i,q) for i,q in enumerate(primes) if es[i]==0]
        if not empty:
            stats[2] += 1
            if 416*sigU-465*U==7:
                hits.append(es)
            return
        I = Q(sigU,U)*prod(sat(q) for i,q in empty)
        diff = I-TARGET
        if diff <= 0:
            stats[0] += 1
            return
        b = 1
        P = prod(q for i,q in empty)
        while I*sum(Q(1,q**(b+1)) for i,q in empty)+Q(7,416*U*P**b) >= diff:
            b += 1
        stats[3] = max(stats[3],b)
        if b == 1:
            stats[1] += 1
        for i,q in empty:
            for a in range(1,b):
                w = q**a
                sw = (q*w-1)//(q-1)
                if gcd(sw,3*5*7*31) != 1:
                    continue
                powers(es[:i]+(a,)+es[i+1:],U*w,sigU*sw)

    powers((0,)*len(primes))
    print('support',primes,'nodes',len(seen),'stats',stats,'hits',len(hits))
    assert not hits


allowed = [q for q in range(43,278) if prime(q) and all((q+1)%r for r in (3,5,7,31))]
assert allowed == [43,67,73,103,127,151,157,163,193,211,241,271,277]
assert prod(Q(q+1,q) for q in allowed) < TARGET
assert -7*pow(465,-1,13)%13 == 11
assert min(e for e in range(1,13) if pow(11,e,13)==1) == 12
assert prod(sat(q) for q in (43,67,73,47,53,59)) < TARGET
print('squarefree tail rank at least 15; rank-six tails have one or two odd exponents before exact exclusion')
