#!/usr/bin/env python3
"""Check local residue control and necessity without the explicit seed families."""
from math import gcd

def local(m,x,y):
    if y%2 and x not in squares[m]:
        return False
    if y%4==2 and x%4!=1:
        return False
    if y%8==4 and x%8==7:
        return False
    return m%3!=0 or x%3!=2 or y%3==0

moduli=(8,16,24,40,56,72,120)
squares={m:{a*a%m for a in range(m) if gcd(a,m)==1} for m in moduli}
def generators(m):
    out=set()
    for prime in range(1,m):
        if gcd(prime,m)!=1:
            continue
        pair=(1,1)
        seen=set()
        while pair not in seen:
            seen.add(pair)
            x,y=pair
            out.add(pair)
            nx=x*prime%m
            pair=(nx,(y+nx)%m)
    return sorted(out)

pair_count=0
for m in moduli:
    possible={(1,1)}
    # Algebraic block-state closure, with all exponent cycles, irrespective
    # of the explicit seed shapes. Products correspond to distinct primes
    # in the specified classes by Dirichlet.
    for a,b in generators(m):
        orbit=list(possible)
        for x,y in orbit:
            q=(a*x%m,b*y%m)
            if q not in possible:
                possible.add(q)
                orbit.append(q)
    expected={(a,b) for a in range(m) if gcd(a,m)==1 for b in range(m) if local(m,a,b)}
    assert possible==expected,(m,possible^expected)
    pair_count+=len(possible)
    print(f"M={m} unrestricted block closure {len(possible)}")
print(f"total pair classes across the moduli {pair_count}")

lim=50001
sigma=[0]*(lim+1)
for d in range(1,lim+1,2):
    for n in range(d,lim+1,2*d):
        sigma[n]+=d
tests=0
for m in moduli:
    for n in range(1,lim+1,2):
        if gcd(n,m)==1:
            assert local(m,n%m,sigma[n]%m),(m,n)
            tests+=1
print(f"literal odd integer checks {tests}")

tests=0
for m in range(1,9):
    nxt=2**(m+1)
    p=2**m-1
    residues=list(range((2**m)-1,nxt,2**m))
    for j in range(1,5):
        e=3**j-1
        for q in residues:
            for r in residues:
                v=pow(q,e,nxt)*pow(r,e,nxt)%nxt
                s=(sum(pow(q,t,nxt) for t in range(e+1))
                   *sum(pow(r,t,nxt) for t in range(e+1)))%nxt
                eps=(p+1)*s-2*(p*v+1)
                assert eps % nxt==2**m
                tests+=1
print(f"Dot's exact first missing bit checks {tests}")
