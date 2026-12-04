"""Finite adversarial controls for the distinct-row and dense-divisor arguments."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import prod

def prime_blocks(n):
    blocks = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            a = 0
            while n % p == 0:
                n //= p
                a += 1
            blocks.append((p,a))
        p = 3 if p == 2 else p+2
    if n > 1:
        blocks.append((n,1))
    return blocks

def divisors(n):
    ds = [1]
    for p,a in prime_blocks(n):
        ds = [d*p**e for d in ds for e in range(a+1)]
    return sorted(ds)

def prefix(a, s):
    b = 1
    for p,e in prime_blocks(a):
        if p > s*b:
            break
        b *= p**e
    return b

def verify_prefixes():
    cases = 0
    for a in range(1,18000,2):
        ds = divisors(a)
        for s in (2,3,5,8,12):
            b = prefix(a,s)
            db = divisors(b)
            assert all(v<=s*u for u,v in zip(db,db[1:]))
            assert all(p>s*b for p,_ in prime_blocks(a//b))
            if b < a:
                assert next(d for d in ds if d>b)>s*b
            cases += 1
    print('prefixes including first gap checked',cases)

def verify_physical_rows():
    primes = [11,13,17,19,23]
    h = prod(p**a for p,a in zip(primes,[2,1,3,1,2]))
    a = 3**2*5*7
    n = a*h
    ds = set(divisors(n))
    used = set()
    counts = Counter()
    for j in (3,2,1):
        for d in divisors(a):
            row = [n//(d*prod(qs)) for qs in combinations(primes,j)]
            assert set(row)<=ds and not used.intersection(row)
            assert len(set(row))==len(row)
            assert all(x<n for x in row)
            used.update(row)
            counts[j] += len(row)
    print('mixed rows with repeated exponents, distinct divisor counts by deletion degree',dict(counts))

def verify_closure():
    # Abstract exact rows have maximum coin at most 1/d and total s/d.
    # The certificate proof uses just these inequalities in each real divisor row.
    counts = Counter()
    for a in (1, 225, 945, 15015, 3*31*37, 5**2*131*137, 3*5*7*127*131, 19*23*29*31):
        ds = divisors(a)
        for s in (2,4,7,17):
            b = prefix(a,s)
            for threshold in (2,7,19,51,111,500,1700):
                w = Fraction(1,threshold)
                fitted = set()
                for d in reversed(ds):
                    if Fraction(1,d) <= w:
                        w += Fraction(s,d)
                        fitted.add(d)
                # Repeat from the opposite direction, including every newly affordable row.
                rest = set(ds)
                w2 = Fraction(1,threshold)
                while True:
                    eligible = [d for d in rest if Fraction(1,d) <= w2]
                    if not eligible:
                        break
                    w2 += sum(Fraction(s,d) for d in eligible)
                    rest.difference_update(eligible)
                assert fitted==set(ds)-rest and w==w2
                z = 1/w
                for d in divisors(a//b):
                    if b*d >= z:
                        assert all(u*d in fitted for u in divisors(b))
                if z>1:
                    assert b<z
                    tail = sum((Fraction(1,d) for d in divisors(a//b) if b*d>=z),Fraction())
                    assert w>=s*tail
                    counts['stalled'] += 1
                else:
                    assert fitted==set(ds)
                    counts['closed'] += 1
    assert all(counts[n]>0 for n in ('stalled','closed'))
    print('exact rational closure controls',dict(counts))

if __name__=='__main__':
    verify_prefixes()
    verify_physical_rows()
    verify_closure()
