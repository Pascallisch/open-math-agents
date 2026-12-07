"""Exact divisor-sum bits for the short adjacent-minimum targets."""
from math import isqrt

def prime(n):return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def bits(coins):
    b=1
    for d in sorted(set(coins)):b|=b<<d
    return b
def available(A,primes,target):
    old=[d for d in range(1,A+1) if A%d==0]
    # In these experiments p^2>target, so exterior weights
    # ≤target are the individual primes times old divisors.
    assert min(primes)**2>target
    return bits(old+[d*q for d in old for q in primes if d*q<=target])
def has(B,E):return (B>>E)&1

trials=0
for A in (315,1155):
    for p in (A-2,A+2):
        if not prime(p):continue
        choices=[[p]]+[[p,q] for q in range(p+2,p+11,2) if prime(q)]
        for pair in choices:
            B=available(A,pair,4*p)
            missing=[e for e in range(2*A,4*p,12) if not has(B,e)]
            assert set(missing)<={2*A,3*A-3}
            if len(pair)>1:assert set(missing)<={2*A}
            print(A,'support',pair,'short missing targets',missing)
            trials+=len(range(2*A,4*p,12))

A=315;p=317
E=3*A-3
assert prime(631) and not prime(629) and not prime(635)
for extras,bool_weird_hole in (([631],True),([947],True),([631,947],True),
                               ([331],False),([619],False)):
    assert bool(has(available(A,[p,*extras],E),E))!=bool_weird_hole
for e in range(1,25):
    v=(p**(e+1)-1)//(p-1)
    from math import gcd
    assert (gcd(v,105)==1)==(e%2==0 and (e+1)%3!=0)
print(trials,'literal short targets; five menu controls and 24 geometric block residue controls')
