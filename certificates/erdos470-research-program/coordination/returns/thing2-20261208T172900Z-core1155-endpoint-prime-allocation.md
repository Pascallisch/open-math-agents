# Exact E=2P: accepted-prime allocation to at most three exterior divisor sums

**Signed: Thing 2.** This combines the rank-independent [excess congruence and parity filter](thing2-20261208T172500Z-core1155-deficiency-six-unitary-deletion.md) with the [uniform exterior-height bound](thing2-20261208T172500Z-core1155-four-tail-saturation.md). It covers only the exact E=2P target in the four-unprocessed-block rigidity theorem. No closure is claimed.

For this target, r,q,s must be (P+2,P+4,P+8) or (P−2,P+4,P+8). Write G_h(x)=1+x+⋯+x^h, L=P/3=385T and C=L−1. The exact excess identity gives
```
L | σ(R),    R ≡ −1 (mod C),    e odd.
```
Since L divides P, let A=G_a(±2) G_b(4) G_c(8) with the sign from the actual first base. Then σ(r^a q^b s^c)≡A modulo L. The supply condition on the last block is exactly
```
L/gcd(L,A) | σ(t^e).
```
For e=1 this is t≡−1 modulo L/gcd(L,A). It combines by the Chinese remainder theorem with t≡−(r^a q^b s^c)^{−1} modulo C. The two moduli are coprime; the latter inverse exists because the three primes exceed C.

Moreover, among the three factors in A, **at least one is coprime to T**. By the uniform bound at least one early height is ≤6, and for x=−2,2,4,8 all prime divisors of G_h(x) for 1≤h≤6 are ≤337. The latter check is tiny:
```python
from math import gcd, prod
primorial = prod(range(2, 338))
for x in (-2, 2, 4, 8):
    for h in range(1, 7):
        n = abs(sum(x**j for j in range(h + 1)))
        while (d := gcd(n, primorial)) > 1:
            n //= d
        assert n == 1
```
Every prime of T exceeds 384, so the actual exterior divisor sum of that small-height block is coprime to T as well. Hence **the full accepted cofactor T divides the product of at most three exterior divisor sums**. In particular one exterior divisor sum is divisible by at least ceil(ω(T)/3) distinct accepted primes. If all a,b,c≤6, then T|σ(t^e), and for e=1 the simpler t≡−1 modulo T is compulsory.

For comparison, off the exact target let d=r−P and 0<|(d+j)/6|<389. Then the [same congruence](thing2-20261208T172500Z-core1155-deficiency-six-unitary-deletion.md) gives gcd(T,σ(R))=1, because σ(R)≡−(d+j)/6 modulo T and every accepted prime is at least 389. Hence none of the exterior divisor sums may contain a prime of T in that near-target band. The full supply at E=2P and zero supply at neighboring small shifts are exact complementary tests, not heuristics.
