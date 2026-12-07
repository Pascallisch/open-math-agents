"""Replay the full physical certificates in exact integers, independent of the search."""
from collections import Counter
from math import gcd, isqrt, prod
from pathlib import Path
import json

def factor(n):
    result = Counter()
    k = 2
    while k*k <= n:
        while n % k == 0:
            result[k] += 1
            n //= k
        k = 3 if k == 2 else k+2
    if n > 1:
        result[n] += 1
    return result

def prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n)+1))

def parameters(a):
    S, rem = divmod(2*a*(a+46)+1383,3)
    assert rem == 0 and S%2
    A = (S+1)//2
    h = prod(l for l,j in factor(A).items() if j%2)
    u = 3*S-14
    ps = (u-a,u,u+a+46)
    assert len(set(ps)) == 3 and all(map(prime,ps))
    E = S*prod(x+1 for x in ps) - 2*A*prod(ps)
    assert E == S+3409
    return A,h,ps,E

rows = json.loads(Path(__file__).with_name('literal-four.json').read_text())
expected = {(42,1),(482,1),(572,7),(572,3221),(572,121),(662,37),(662,47)}
assert len(rows) == len(expected) and {(r['a'],r['c']) for r in rows} == expected
for row in rows:
    a,c,terms = row['a'],row['c'],row['divisors']
    A,h,ps,e = parameters(a)
    Z = A*h*c*c*prod(ps)
    assert len(terms) == len(set(terms))
    assert all(0 < n < Z and Z%n == 0 for n in terms)
    assert sum(terms) == e*h*c*c
    print(a,c,len(terms),sum(terms))

# At the lower two heights for a=572, the exact block's sigma forces
# respectively 7 or 3221 into B; v11(B)>=2 supplies c=121 directly.
A,h,_,_ = parameters(572)
assert A == h == 11*10733 and prime(10733)
for height, ell in [(2,7),(4,3221)]:
    assert prime(ell)
    assert sum(11**j for j in range(height+1)) % ell == 0
    assert gcd(ell, (2*A-1)*h) == 1
# At a=662, v47(B)=0 forces 37; every higher height supplies c=47.
A,h,_,_ = parameters(662)
assert A == h == 47*3329 and prime(3329)
assert prime(37) and (1+47+47**2)%37 == 0 and gcd(37,(2*A-1)*h) == 1
