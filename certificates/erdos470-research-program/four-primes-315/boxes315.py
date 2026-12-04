"""Independent exponent-box cover for a fixed 315 core and four large fresh primes.

The smallest fresh prime is at least 311. Every index comparison uses integers.
Singleton corners are checked by exact full-row and proper-row interval arithmetic.
"""
from collections import Counter
from functools import cache
from itertools import combinations
from math import isqrt, prod
import sys


@cache
def block(p, a):
    v = p**a
    return v, (v*p - 1)//(p-1)


def primes_to(limit):
    mark = bytearray([1])*(limit+1)
    mark[:2] = b'\0\0'
    for i in range(2, isqrt(limit)+1):
        if mark[i]:
            mark[i*i:limit+1:i] = bytes((limit-i*i)//i+1)
    return [i for i in range(311, limit+1) if mark[i]]


def prime_stream():
    # Independent of any presumed last-prime ceiling.
    n = 311
    while True:
        if all(n%d for d in range(2, isqrt(n)+1)):
            yield n
        n += 2


def triples():
    # Bound three saturated factors before using the stricter last-prime ceiling.
    pool = []
    for p in prime_stream():
        if 624*311*313*p**2 <= 630*310*312*(p-1)**2:
            break
        pool.append(p)
    for ps in combinations(pool,3):
        if 624*prod(ps)*ps[-1] <= 630*prod(p-1 for p in ps)*(ps[-1]-1):
            continue
        yield ps


def acceptable(h, sigma, es, ps, stats):
    e = sigma - 2*h
    if e == 0:
        return
    ds = [1,3,5,7,9,15,21,35,45,63,105,315]
    for p,a in zip(ps,es):
        old = ds[:]
        for j in range(1,a+1):
            v = p**j
            if v > e:
                break
            ds.extend(d*v for d in old if d*v <= e)
    ds = sorted(d for d in ds if d <= e and d != h)
    for cut in (1800, 10000, 65000):
        low, total, i = 1, 0, 0
        while i<len(ds) and total+ds[i] <= cut:
            total += ds[i]
            low |= low << ds[i]
            i += 1
        for reserve in (0, 20, 100):
            target = e
            for d in reversed(ds[i:]):
                if d <= target-reserve:
                    target -= d
            if target <= total and (low >> target)&1:
                stats['explicit semiperfect corners'] += 1
                return
    # Exact fallback on distinct divisor weights. Truncate only above the target.
    spans = [(0,0)]
    for d in ds:
        spans = add_weight(spans,d,e)
        if spans[-1][1] == e:
            stats['exact interval fallback corners']+=1
            return
    raise ArithmeticError((ps,es,h,e))


def add_weight(spans, d, cap):
    from heapq import merge
    shifted = ((lo+d,min(cap,hi+d)) for lo,hi in spans if lo+d<=cap)
    joined = []
    for lo,hi in merge(spans,shifted):
        if joined and lo <= joined[-1][1]+1:
            if hi>joined[-1][1]:
                joined[-1]=(joined[-1][0],hi)
        else:
            joined.append((lo,hi))
    return joined


@cache
def prefix_intervals(triple):
    ds = [d for d in range(1,316) if 315%d==0]
    for p in triple:
        ds += [d*p for d in ds]
    ds.sort()
    spans = [(0,0)]
    for d in ds[:-1]:
        spans=add_weight(spans,d,sum(ds))
    return add_weight(spans,ds[-1],sum(ds)),spans


def singleton(ps,e):
    full,proper=prefix_intervals(ps[:-1])
    t=ps[-1]
    for lo,hi in full:
        if lo>e:
            break
        lower=max(0,(e-hi+t-1)//t)
        upper=(e-lo)//t
        if lower<=upper and any(a<=upper and b>=lower for a,b in proper):
            return
    raise ArithmeticError((ps,e))


def cover(ps,es,mask,stats):
    stats['boxes'] += 1
    bs = [block(p,a) for p,a in zip(ps,es)]
    h = 315*prod(v for v,_ in bs)
    sigma = 624*prod(s for _,s in bs)
    if sigma >= 2*h:
        if es == (1,1,1,1):
            singleton(ps,sigma-2*h)
            stats['exact singleton corners'] += 1
        else:
            acceptable(h, sigma, es, ps, stats)
        stats['largest index exponent'] = max(stats['largest index exponent'],max(es))
        return
    top = 624*prod(p if mask>>i&1 else s for i,(p,(_,s)) in enumerate(zip(ps,bs)))
    bot = 630*prod(p-1 if mask>>i&1 else v for i,(p,(v,_)) in enumerate(zip(ps,bs)))
    if top <= bot:
        stats['deficient boxes'] += 1
        return
    i = min((j for j in range(4) if mask>>j&1),key=lambda j:ps[j]**(es[j]+1))
    cover(ps,es,mask^(1<<i),stats)
    nxt = list(es)
    nxt[i] += 1
    cover(ps,tuple(nxt),mask,stats)


def run():
    stats=Counter()
    regions=[]
    for ps in triples():
        saturations=[7] if ps != (311,313,317) else [1,2,4]
        ceilings = []
        for free in saturations:
            num = 624*prod(p if free>>i&1 else p+1 for i,p in enumerate(ps))
            den = 315*prod(p-1 if free>>i&1 else p for i,p in enumerate(ps))
            assert num<2*den, ps
            ceilings.append((2*den-1)//(2*den-num))
        if max(ceilings)>ps[-1]:
            regions.append((ps,list(zip(saturations,ceilings))))
    cap = max(c for ps,cells in regions for _,c in cells)
    primes=primes_to(cap)
    from bisect import bisect_right
    for triple,cells in regions:
        for last in primes[bisect_right(primes,triple[-1]):bisect_right(primes,max(c for _,c in cells))]:
            ps=(*triple,last)
            stats['distinct supports'] += 1
            for free,c in cells:
                if last<=c:
                    cover(ps,(1,1,1,1),free|8,stats)
    print('Largest possible fourth prime as integer bound',cap)
    print(dict(sorted(stats.items())))


if __name__=='__main__':
    # Triple with two repetitions already contains a semiperfect divisor.
    for exps in ((1,2,2),(2,1,2),(2,2,1)):
        ps=(311,313,317)
        terms=[block(p,a) for p,a in zip(ps,exps)]
        h=315*prod(v for v,_ in terms)
        sigma=624*prod(s for _,s in terms)
        assert sigma>2*h
        acceptable(h,sigma,exps,ps,Counter())
    for n in (945,1575,2205):
        bits=1
        for d in range(1,n):
            if n%d==0:
                bits|=bits<<d
        assert (bits>>n)&1
    run()
