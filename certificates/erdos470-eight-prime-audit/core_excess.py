"""Exact lower bound for the excess of a weird multiple of the exceptional core."""
from itertools import combinations
from math import gcd,isqrt,prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from low_prime_profiles import proper, small_margin_replay

BASES=(3,5,7,11,547,1291)
M=prod(BASES)
S=prod(p+1 for p in BASES)

def prime(p):
    return p>2 and p%2 and all(p%d for d in range(3,isqrt(p)+1,2))

def forced_representable(t):
    # Proper sums have margin 3, and also attain 0,1,T-1,T.
    T=S-M
    return any(d in (0,1,T-1,T) or 3<=d<=T-3 for d in (t,t-M))

def check():
    assert (M,S)==(815634435,1631268864)
    ds=proper(BASES)
    assert sum(ds)==M-6 and small_margin_replay(ds,3)==2
    # The two long intervals are [3,M-9] and [M+3,2M-9].
    for lo,hi in ((1,2),(M-8,M+2),(2*M-8,S)):
        assert all(forced_representable(e) for e in range(lo,hi+1) if e%36 in (6,30))
    # After one tail prime p, q<8Mp/(6p-S), decreasing with p.
    floor=M-4
    upper=(8*M*floor-1)//(6*floor-S)
    assert upper==2*M+1
    # For E>=2M+6 and E<=3M-13, E-q and E-p lie between 3 and 2M-9.
    # Thus only these odd holes near M can evade both single-prime shifts.
    holes=[h for h in range(-8,3) if h%2==0 and not forced_representable(M+h)]
    assert holes==[-8,-4,-2,2]
    for e in range(S+1,S+1_000_000):
        if e%36 not in (6,30): continue
        if e==2*M:
            # For the potential small exception p>=M-4 check every prime
            # near the core gap. Smaller shifted sums are within [3,M-9].
            assert e-1359390724>=3 and e-floor<=2*M-9
            possible=[e-M-h for h in holes]
            assert not any(prime(t) and floor<=t<=1359390724 for t in possible)
            continue
        assert 3<=e-upper and e-floor<=2*M-9
        suspects=sorted(e-M-h for h in holes if e-M-h>=floor and prime(e-M-h))
        pairs = [(p,q) for p,q in combinations(suspects,2)
                 if e % gcd(2*M*p*q, S*(p+1)*(q+1)) == 0]
        if pairs:
            print('first uncovered excess',e,'possible first two tail primes',pairs)
            return e,pairs
    raise AssertionError('widen scan')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('enable assertions')
    print('core',M,'divisor sum',S)
    assert check() == (1631269518, [(815635081,815635091)])
