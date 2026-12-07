"""Verify the primitive exclusions, including primality, using only integer arithmetic."""
import json
from functools import lru_cache
from math import gcd, isqrt, prod
from pathlib import Path

root = Path(__file__).resolve().parent
proof = json.loads((root/'census.json').read_text())
assert proof['limit'] == 10000
prime_data = proof['primality']
rows = {int(t):row for t,row in proof['parameters'].items()}
# The three parameter polynomials are all bounded by this endpoint.
top = 3*(120*10000**2+13)+8+30*10000
sieve = bytearray(b'\1')*(isqrt(top)+1)
sieve[0:2] = b'\0\0'
for p in range(2,isqrt(len(sieve)-1)+1):
    if sieve[p]:
        sieve[p*p::p] = bytes(1+(len(sieve)-1-p*p)//p)
small = [p for p in range(2,len(sieve)) if sieve[p]]

@lru_cache(None)
def prime(n):
    if n < 2:
        return False
    if n < len(sieve):
        return bool(sieve[n])
    if n <= top:
        for p in small:
            if p*p > n:
                break
            if n%p == 0:
                return False
        return True
    # Full factorization of n-1 plus separate Lucas witnesses for each factor.
    entries = prime_data[str(n)]
    assert len({p for p, power, a in entries}) == len(entries)
    assert all(2 <= p < n and power >= 1 and prime(p) for p, power, a in entries)
    assert prod(p**power for p, power, a in entries) == n-1
    assert all(pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//p,n)-1,n)==1
               for p, power, a in entries)
    return True

def valuation(n,p):
    v = 0
    while n%p == 0:
        n //= p
        v += 1
    return v

def label_impossible(q,length):
    # An odd block length smaller than length is forced by the deletion bound.
    return not any(q*(q-1)%j==0 for j in range(3,length,2))

def check(t,record,s,a,e,primes):
    T=prod(primes)
    numerator=e+2*a*T
    assert s*(prod(x+1 for x in primes)-T)-T==e
    length, minimal_sum=1,1
    while e*minimal_sum<numerator:
        length+=1
        minimal_sum=3*minimal_sum+1
    if 'q' in record:
        q=record['q']
        assert prime(q) and (s%q==0 or valuation(a,q)%2==1)
        assert label_impossible(q,length)
        return

    def verify_node(node,p,min_v):
        assert prime(p) and min_v>=1
        if node[0]=='outside':
            assert node[1]==p and p in primes
            return
        if node[0]=='order':
            assert node[1]==p and (s%p==0 or 2*((min_v+1)//2)>valuation(a,p))
            assert label_impossible(p,length)
            return
        base, claimed, branches=node
        assert base==p and claimed==min_v
        v=2*((min_v+1)//2)
        for height, sigma, child in branches:
            assert height==v and sigma==(p**(v+1)-1)//(p-1)
            assert e*sigma<numerator
            q=child[1] if isinstance(child[0],str) else child[0]
            assert prime(q)
            excess_v=valuation(sigma,q)-valuation(s,q)
            assert excess_v>0
            verify_node(child,q,valuation(a,q)+excess_v)
            v+=2
        assert e*((p**(v+1)-1)//(p-1))>=numerator

    node=record['tree']
    p=node[1] if isinstance(node[0],str) else node[0]
    assert prime(p) and a%p==0
    verify_node(node,p,valuation(a,p))

seen=set()
for t in range(1,proof['limit']+1):
    s=120*t*t-64*t+13
    a=(s+1)//2
    u=3*s+8
    primes=(u-30*t,u,u+30*t-16)
    e=2*s-268
    if e>0 and all(prime(p) for p in primes):
        assert len(set(primes))==3
        check(t,rows[t],s,a,e,primes)
        seen.add(t)
assert seen==set(rows)
print('Positive normalized excess, three distinct primes, 1 <= t <= 10000:',len(rows))
print('Immediate order exclusions:',sum('q' in x for x in rows.values()))
print('Forced prime-power exclusions:',sum('tree' in x for x in rows.values()))
print('Every compatible core is excluded from a least odd weird number.')
