"""Cover all exponent vectors on a given finite odd-prime menu by exact index boxes."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import prod
from hashlib import sha256
from sympy import primerange
import sys


@lru_cache(maxsize=None)
def index(q,e):
    return Fraction(q,q-1) if e is None else Fraction(q**(e+1)-1,(q-1)*q**e)


def index_box(primes,vec):
    return prod(index(q,e) for q,e in zip(primes,vec))


def minimal(primes,upper):
    # The caller proved the upper-corner limiting index exceeds 2.
    trial=1
    while True:
        es=[trial if e is None else e for e in upper]
        sigma=index_box(primes,es)
        if sigma>2:break
        trial*=2
    for i in range(len(primes)-1,-1,-1):
        q,e=primes[i],es[i]
        base=sigma/index(q,e)
        lo,hi=0,e
        while lo<hi:
            m=(lo+hi)//2
            if base*index(q,m)>2:hi=m
            else:lo=m+1
        sigma=base*index(q,lo)
        es[i]=lo
    assert sigma>2
    for q,e in zip(primes,es):
        assert e==0 or sigma*index(q,e-1)/index(q,e)<=2
    return tuple(es)


def divisor_witness(primes,es):
    ds=[1]
    for q,e in zip(primes,es):
        if e:
            ds=[x*q**i for i in range(e+1) for x in ds]
    ds.sort()
    n=ds[-1];E=sum(ds)-2*n
    assert E>0
    target=min(E,n)
    for ceiling in (1024,8192,65536,1000000):
        last=min(ceiling,target)
        reserve=min(last//2,16384)
        mask=(1<<(last+1))-1
        bits=1
        small=[]
        rest=[]
        for d in ds[:-1]:
            if d<=last:
                new=(bits|bits<<d)&mask
                if new!=bits:
                    small.append((d,bits))
                    bits=new
                else:
                    rest.append(d)
            else:
                rest.append(d)
        left=target
        picked=[]
        for d in reversed(rest):
            if left<=last and bits>>left&1:
                break
            if d<=left-reserve:
                left-=d
                picked.append(d)
        if left>last or not bits>>left&1:continue
        for d,old in reversed(small):
            if not (old>>left)&1:
                assert left>=d
                left-=d
                picked.append(d)
        assert left==0 and sum(picked)==target
        assert len(picked)==len(set(picked)) and all(x<n and n%x==0 for x in picked)
        return n,E,tuple(sorted(picked))
    return n,E,None


def check(top):
    primes=list(primerange(3,top+1))
    memo={}
    work=[((0,)*len(primes),(None,)*len(primes))]
    counts=Counter()
    failures=[]
    while work:
        low,up=work.pop()
        counts['boxes']+=1
        if index_box(primes,up)<=2:
            counts['deficient']+=1
            continue
        es=minimal(primes,up)
        if es not in memo:
            record=divisor_witness(primes,es)
            memo[es]=record
            if record[2] is None:
                print('first-abundant lacking quick witness',top,record[:2],es,flush=True)
                failures.append(es)
                if len(failures)>10:break
        # Complement of the cone x>=es, cut disjointly within this box.
        lo=list(low)
        for i,e in enumerate(es):
            if e>lo[i]:
                u=list(up);u[i]=e-1
                work.append((tuple(lo),tuple(u)))
                lo[i]=e
    digest=sha256()
    for es,(n,E,picked) in sorted(memo.items()):
        digest.update(str((es,n,E,picked)).encode()+b'\n')
    print('smooth',top,'boxes',dict(counts),'minimal abundant',len(memo),'largest N',max((r[0] for r in memo.values()),default=1),'largest exponent',max((max(es) for es in memo),default=0),'failures',len(failures),'sha256',digest.hexdigest(),flush=True)
    return len(failures)==0


if __name__=='__main__':
    for top in map(int,sys.argv[1:]):
        assert check(top)
