"""Exact modular checks. Each row is a sufficient forced chain, not an exhaustive list."""
from math import isqrt


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))


for a, primes in ((2,(241,46273)),(3,(97,782209)),(4,(193,)),(5,(6700417,)),(6,(769,)),(10,(12289,)),(11,(319489,))):
    m=3*2**a
    for p in primes:
        assert prime(p) and p % 24 == 1 and m % p
        assert pow(2,m,p)==p-1 and pow(2,m,p*p)!=p*p-1
        m*=p
    print(a,primes,m)
