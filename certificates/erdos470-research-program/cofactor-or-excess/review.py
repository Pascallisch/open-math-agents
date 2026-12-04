"""Entirely rational checks on the two envelopes and actual small odd abundance controls."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, isqrt, prod
from random import Random


def divisorsum(p, e):
    return (p**(e+1)-1)//(p-1)


def prime(n):
    return n>=2 and all(n%i for i in range(2,isqrt(n)+1))


def hard(ps, es):
    r=len(ps)
    u=ps[0]
    w=ps[-1]-u
    if 4*u<=r*(w+1)**2:
        return 0
    f=prod(p**e for p,e in zip(ps,es))
    g=prod(divisorsum(p,e) for p,e in zip(ps,es))
    phase=sum(ps)+es.count(1)+comb(r,2)-Q(r*r*g,g-f)
    assert phase>Q(3*r**3,25*u)
    assert phase>Q((w+1)**2,16*(u+w))
    assert phase<Q(r*(w+1)**2,4*u)
    assert Q((g-f)*phase,r*r)>Q(r*r*f,10*u*u)
    return 1


def main():
    random=Random(470061)
    tests=0
    for r in range(3,13):
        for start in [31,37,67,83,127,997,100003,33554393]:
            ps=[j for j in range(start,start+10*r+10) if j%6 in (1,5)]
            layouts=[ps[:r],ps[-r:]]
            layouts.extend(sorted(random.sample(ps,r)) for _ in range(4))
            for row in layouts:
                masks=product(range(1,5),repeat=r) if r<=4 else (
                    [1]*r,[2]*r,[3]*r,[14]*r,[random.randrange(1,17) for _ in row])
                for es in masks:
                    tests+=hard(row,es)
    actual=0
    pool=[p for p in range(3,50) if prime(p)]
    for bases in combinations(pool,5):
        for es in [(1,1,1,1,1),(3,2,2,1,1),(4,3,1,2,3),(2,1,4,3,2)]:
            n=prod(p**e for p,e in zip(bases,es))
            excess=prod(divisorsum(p,e) for p,e in zip(bases,es))-2*n
            if excess<=0:
                continue
            for r in (3,4,5):
                for js in combinations(range(5),r):
                    u=bases[js[0]]; w=bases[js[-1]]-u
                    f=prod(bases[j]**es[j] for j in js)
                    if 10*u*u*excess<=r*r*f:
                        assert n//f*r*r*(w+1)**2>2*u*u
                    actual+=1
    for r in range(4,300):
        v=Q(21,25)*Q((r-1)*(3*r-5),4)
        b=Q(r*r,12)+Q(11,10)
        assert b<Q(2,3)*v and v-b>Q(3*r*r,25)
    print("Hard-range exact prime-residue/exponent configurations:",tests)
    print("Selected subsets of actual odd abundant controls:",actual)
    print("Exact lower envelope and coefficient controls at ranks 4 through 299.")


if __name__=="__main__":
    main()
