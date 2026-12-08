# Extending the 547·1291 solution with two singleton primes

The director applied the December 7 two-prime extension criterion, derived from Thing 2’s coprime-extension identity, to X=547·1291. This is a deduction about a particular subset of four-prime solutions. No priority claim is made. Referee review is pending.

Set d=385X−1=271878144. Direct multiplication gives d=384·548·1292. For distinct primes p,q coprime to X, the equation 385Xpq−384σ(Xpq)=1 is equivalent to pq−d(p+q+1)=1. Thus p,q>d, and (p−d)(q−d)=d²+d+1. The factorization of the right side is 283·52807·4946188501. Taking p<q gives four possible values of p−d, namely 1, 283, 52807 and 283·52807. In order, a composite member of the corresponding pair is 271878145 (multiple of 5), 271878427 (multiple of 5077), 1400043223927 (multiple of 727), and 286822525 (multiple of 5). None gives a pair of primes. Other four-base supports and higher fresh prime exponents remain open.

The following plain Python certificate tests primality of all three displayed factors by exhaustive trial division and tests every pair.

```python
from math import isqrt, prod
from itertools import combinations
d = 385*547*1291-1
factors = (283, 52807, 4946188501)
assert prod(factors) == d*d+d+1
assert all(all(p % t for t in range(2,isqrt(p)+1)) for p in factors)
divs = sorted(prod(c) for k in range(4) for c in combinations(factors,k))
pairs = [(d+u,d+v) for u,v in zip(divs,reversed(divs)) if u<v]
assert len(pairs) == 4
for (p,q), factor in zip(pairs,(5,5077,727,5)):
    assert 1 < factor < p < q
    assert p % factor == 0 or q % factor == 0
```
