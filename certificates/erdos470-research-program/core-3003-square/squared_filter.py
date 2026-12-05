"""Outward-rounded necessary reciprocal-cube counts for two outside primes."""
from bisect import bisect_left, bisect_right
from collections import Counter
from itertools import product
from functools import lru_cache
from math import gcd, prod
import json
from pathlib import Path
from sympy import factorint, legendre_symbol, jacobi_symbol
from close_pair import V, Y, K, X, sieve

UNIT=10**60
HERE=Path(__file__).resolve().parent

def ceildiv(n,d):
    return -(-n//d)

@lru_cache(None)
def eligible(p):
    phi=p*p+p+1
    if gcd(X,phi)>1 or jacobi_symbol(182,phi)!=1:
        return False
    # Entire factorization can be checked by the director's independent verifier.
    return all(legendre_symbol(182,int(l))==1 for l in factorint(phi))

def cube_window(primes,old,outs,k,x=X,k0=K):
    B0=prod(primes)
    F=prod(p-1 for p in primes)
    A=k0*B0-x*F
    assert 0<A*V**3<k*k0*B0
    low=(UNIT*A)//(k0*B0)-ceildiv(UNIT*k,V**5)
    # B>V^6 in this family suffices for the stationary correction.
    high=ceildiv(UNIT*A,k0*B0)+ceildiv(UNIT*k*(k-1),2*V**6)+ceildiv(UNIT,k0*V**6)
    if sum(ceildiv(UNIT,p**3) for p in primes)<low:
        return []
    cheap=[p for p in primes if p%3==2 and gcd(X,p*p+p+1)==1 and jacobi_symbol(182,p*p+p+1)==1]
    if sum(ceildiv(UNIT,p**3) for p in cheap)<low:
        return []
    permitted=[p for p in old if eligible(p)]
    rounded=[UNIT//p**3 for p in permitted]
    prefix=[0]
    for x in rounded:
        prefix.append(prefix[-1]+x)
    rows=[]
    for flags in product(*[(0,1) if eligible(p) else (0,) for p in outs]):
        extra=sum(f*(UNIT//p**3) for p,f in zip(outs,flags))
        for j in range(len(permitted)+1):
            need=sum(flags)+j
            smallest=prefix[-1]-prefix[len(permitted)-j]+extra
            largest=prefix[j]+extra+need
            if smallest<=high and largest>=low:
                rows.append([*flags,j])
    return rows

def main():
    found=json.loads((HERE/'close-pair.json').read_text())['rows']
    flags=sieve(Y)
    palette=[p for p in range(V+1,Y+1) if flags[p]]
    survivors=[]
    counts=Counter()
    for first,last,k,p,q in found:
        a,b=bisect_left(palette,first),bisect_right(palette,last)
        old=palette[a:b]
        assert len(old)+2==k and p not in old and q not in old
        assert 0<q-p<=2000 and flags[p] and flags[q]
        options=cube_window(old+[p,q],old,(p,q),k)
        counts['checked']+=1
        if options:
            counts['survivors']+=1
            survivors.append(dict(first=first,last=last,k=k,p=p,q=q,options=options))
    print(json.dumps(dict(counts=counts,survivors=survivors),separators=(',',':')))

if __name__=='__main__':
    main()
