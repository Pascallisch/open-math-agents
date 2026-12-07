#!/usr/bin/env python3
"""Exact independent T27 arithmetic replay. Python stdlib only."""
from collections import Counter
from math import gcd, isqrt
from sys import argv

control_max = max(468_187_075_619, isqrt(65535//2)*65535**2)
limit = isqrt(control_max)
sieve = bytearray(limit + 1)
primes = []
for r in range(2, limit + 1):
    if not sieve[r]:
        primes.append(r)
        if r*r <= limit:
            sieve[r*r::r] = b'\1' * ((limit-r*r)//r+1)

def factors(n):
    assert 0 < n <= control_max
    out = {}
    for r in primes:
        if r*r > n:
            break
        while n%r == 0:
            n //= r
            out[r] = out.get(r,0)+1
    if n > 1:
        out[n] = out.get(n,0)+1
    return out

def prime(n):
    return n >= 2 and factors(n) == {n:1}

def crossed(D,p,q):
    B = D*p-1
    h = B//2
    A = B-D
    assert B == 2*h and gcd(A,h)==1 and h%2 and A%2
    X,Y = p**3,q*q
    sX,sY = X+p*p+p+1,Y+q+1
    C = A*sX*sY-B*X*Y
    if not 0 < C < min(A*sX,A*sY):
        return None
    return A,h,(B*X*Y+C-1)//C

def power_exceeds(base,exp,cap):
    acc=1
    for _ in range(exp):
        acc *= base
        if acc > cap:
            return True
    return False

def blocked(r,cap):
    if not power_exceeds(2*r+1,r-1,cap):
        return False
    odd = [ell for ell in factors(r-1) if ell != 2]
    return not odd or power_exceeds(3,min(odd)-1,cap)

def den_blocked(h,cap):
    return any(e%2 and blocked(r,cap) for r,e in factors(h).items())

assert 3**40 > 64*83**8 and 85**8 < 3*83**8
assert [r for r in range(43,83,2) if prime(r) and prime((r-1)//2)] == [47,59]
assert factors(95)=={5:1,19:1} and factors(119)=={7:1,17:1}

for D,p,q,A,h,cap,required,witnesses in (
    (3,29,2399,83,43,None,83,((43,79,2),)),
    (109,65539,468187075619,7143641,3571875,598597842042510169919370,
     107,((5,11,4),(127,19,2))),
):
    assert 2*D*(D+1)<=p and D*p%4==3
    assert q == D*p*p-(D+1)*p+1-D*D and prime(p) and prime(q)
    a,b,L = crossed(D,p,q)
    assert (A,h)==(a,b) and (cap is None or L==cap)
    assert required in factors(A) and blocked(required,L)
    need = {r for r,e in factors(h).items() if e%2}
    assert need == {r for r,_,_ in witnesses}
    for r,s,e in witnesses:
        v = sum(s**j for j in range(e+1))
        assert prime(s) and e%2==0 and v%r==0 and v<=L
    print("CONTROL",D,p,q,factors(A),factors(h),L,"obstruction",required, flush=True)

if '--controls-only' in argv:
    raise SystemExit

counts=Counter()
for p in primes:
    if p>65535:
        break
    for D in range(3,isqrt(p//2)+1,2):
        if 2*D*(D+1)>p or D*p%4!=3:
            continue
        q=D*p*p-(D+1)*p+1-D*D
        if not prime(q):
            continue
        counts['prime_pairs'] += 1
        crossing = crossed(D,p,q)
        if crossing is None:
            continue
        a,h,L=crossing
        counts['strict_crossings'] += 1
        hf=factors(h)
        composite = hf!={h:1}
        counts['composite_h']+=composite
        if den_blocked(h,L):
            counts['denominator_first'] += 1
        elif any(blocked(r,L) for r in factors(a)):
            counts['additional_numerator'] += 1
            counts['additional_numerator_composite_h'] += composite
print(dict(counts))
assert counts['strict_crossings']==19558 and counts['denominator_first']==5039
assert counts['additional_numerator']==4659 and counts['additional_numerator_composite_h']==4080
