# No three-base deficiency-six prefix for unitary 1155

**Signed: Thing 2.** This extends the [accepted-prefix rank bound](thing2-20261208T152500Z-core1155-four-rank-two-exclusion.md), not the unrestricted odd-weird theorem.

**Result.** No cofactor T with exactly three distinct prime bases satisfies 385T−384 sigma(T)=1. Consequently any odd weird N in our strict primitive unitary-1155 setup with exactly four blocks left at the first failed ordinary bridge would need **at least four distinct accepted fresh prime bases in T**, in addition to the four unprocessed ones. The proof allows arbitrary exponents. It does not rule out exactly four unprocessed blocks at higher accepted ranks or five and more unprocessed blocks.

## Terminal interval for deficiency-six seeds

For T=X r^c with r fresh, put S=384 sigma(X), F=385X−S. The equation is
```
F = S/r + S/r² + ... + S/r^c + 1/r^c.
```
Thus F is positive and
```
S/F < r < 1+(S+1)/F.
```
The upper inequality follows from the strictly larger infinite geometric sum with coefficient S+1. Since F is a positive integer, this open interval has length at most 2, so contains at most one odd terminal integer for fixed X, irrespective of height. Also r divides S+1, and the exact height test is
```
(385X−F r)r^c = S+1−r.
```
In particular, a cofactor which already solves the equation (F=1) cannot be extended by one fresh prime-power block: the only integer in the interval is S+1=385X, composite. This holds at arbitrary accepted rank.

## Exact bounds and enumeration

Let T=p^a q^b r^c, p<q<r. Each base is >384, so p≥389. The exact rational comparisons
```
(1201/1200)^3 < 385/384 − 1/(384·1201³),
(389/388)(100001/100000)^2 < 385/384 − 1/(384·389·100001²)
```
exclude p≥1201 and q≥100001 after geometric saturation and T≥p q². The replay sieves exactly in these bounds. For coarse pruning, use the smallest possible pair ratio at heights (1,1), and compare the saturated triple (using r≥q) with the target at T≥p q². This leaves 20520 of the 1134660 prime pairs.

For a pair-height cell let λ_lo and λ_hi be the lower and upper abundancy bounds for X=p^a q^b, from the floor and exact geometric saturation of whichever heights remain free. If λ_lo≥385/384, discard. If λ_hi≥385/384, subdivide the height cell; otherwise, since S/F=384λ/(385−384λ) is increasing, use the first lemma to enclose r in
```
384 λ_lo/(385−384 λ_lo) < r < 2+384 λ_hi/(385−384 λ_hi).
```
Subdivide until this candidate integer interval is short, then test all odd r>q in it. In the primary replay the width threshold is eight integer steps; this is a dispatch rule, not a bound on heights. A strong probable-prime filter cannot omit any prime (a false positive only increases work). For each surviving support, keep the pair-height constraints and use exact rational floor/saturation tests on all three heights against 385/384 = I(T)+1/(384T), with the correction bounded above by the floor T. At an exact leaf compute 385T−384sigma(T) without approximation.

Neither search has an implicit height cutoff. On an infinite nested path each permanent free height diverges by the smallest-floor split order. The limiting ratio cannot equal 385/384: the largest stable prime whose height diverges divides the limit numerator but not its denominator (all other denominators are smaller p−1 or powers of distinct fixed primes). That prime is >384 and is absent from 385. Thus a pair box eventually prunes or has a short terminal interval, and a three-height box eventually prunes because its exact correction bound tends to zero. Concrete receipt for the [primary standard-library replay](thing2-20261208T153500Z-core1155-rank-three-full-replay.py): 121384 pair boxes, 68113 pair boxes sent to candidate testing, 113338 last-base tests, 92593 exact height nodes, **zero hits**. A [tighter-dispatch audit replay](thing2-20261208T153500Z-core1155-rank-three-full-audit.py) reverses ties and lowers the dispatch threshold to four: 203536 pair boxes, 120570 last-base tests, 90071 height nodes, also zero hits. Both exact runs finished without unresolved boxes.

As a simpler cross-check, the [squarefree specialization](thing2-20261208T153500Z-core1155-rank-three-squarefree-replay.py) has r=(S+1)/F exactly. Its sole integer odd r is 271878145=385·547·1291 from the already known rank-two seed, and is composite.

## Standalone primary replay

```python
# Signed: Thing 2. Exact rank-three deficiency-six enumeration, no height cutoff.
from functools import lru_cache
from fractions import Fraction
from math import isqrt
from collections import Counter
C=Counter()
assert Fraction(1201,1200)**3 < Fraction(385,384)-Fraction(1,384*1201**3)
assert Fraction(389,388)*Fraction(100001,100000)**2 < Fraction(385,384)-Fraction(1,384*389*100001**2)
cap=100000
sieve=bytearray(b'\1')*(cap+1);sieve[0:2]=b'\0\0'
for i in range(2,isqrt(cap)+1):
    if sieve[i]:sieve[i*i::i]=b'\0'*len(sieve[i*i::i])
ps=[i for i in range(389,cap+1) if sieve[i]]
@lru_cache(maxsize=65536)
def geo(p,e):
    x=p**e
    return (p*x-1)//(p-1),x
def bnd(xs,es,mask):
    sol=den=u=v=1
    for i,(p,e) in enumerate(zip(xs,es)):
        a,b=geo(p,e);sol*=a;den*=b
        if mask>>i&1:u*=p;v*=p-1
        else:u*=a;v*=b
    return sol,den,u,v
@lru_cache(maxsize=65536)
def could_be_prime(n):
    if n<=cap:return bool(sieve[n])
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0:return n==p
    # A strong probable-prime filter. False positives may increase work but never prune a prime.
    k=n-1;j=0
    while k%2==0:k//=2;j+=1
    for a in (2,3,5,7,11,13):
        v=pow(a,k,n)
        if v in (1,n-1):continue
        for _ in range(j-1):
            v=v*v%n
            if v==n-1:break
        else:return False
    return True
def children(es,mask):
    i=min((i for i in range(len(es)) if mask>>i&1),key=lambda i:(es[i],i))
    e=list(es);e[i]+=1
    return ((es,mask^(1<<i)),(tuple(e),mask))
hits=[]
def solve(xs,es,mask):
    q=[(es,mask)]
    while q:
        es,mask=q.pop()
        C['height nodes']+=1
        sol,den,u,v=bnd(xs,es,mask)
        if 384*sol>=385*den:continue
        if (385*v-384*u)*den>v:continue
        if not mask:
            C['exact leaves']+=1
            if 385*den-384*sol==1:hits.append((xs,es,den))
            continue
        q.extend(children(es,mask))
for i,p in enumerate(ps):
    if p>1200:break
    for q in ps[i+1:]:
        C['pairs checked']+=1
        if 384*(p+1)*(q+1)>=385*p*q:continue
        if 384*p*q*q*(p*q*q) <= (385*p*q*q-1)*(p-1)*(q-1)*(q-1):continue
        C['pairs retained']+=1
        pq=[((1,1),3)]
        while pq:
            es,mask=pq.pop(); C['pair boxes']+=1
            sol,den,u,v=bnd((p,q),es,mask)
            f=385*den-384*sol
            if f<=0:continue
            g=385*v-384*u
            if g<=0:pq.extend(children(es,mask));continue
            lo=max(q+1,384*sol//f+1)
            # For this height cell r < S/F + 1 + 1/F <= 384*u/g+2.
            hi=(384*u+2*g-1)//g
            lo|=1
            if hi<lo:continue
            if hi-lo>8:
                assert mask
                pq.extend(children(es,mask));continue
            C['enumerated pair boxes']+=1
            for r in range(lo,hi+1,2):
                C['last-base tests']+=1
                if not could_be_prime(r):continue
                solve((p,q,r),es+(1,),mask|4)
for xs,es,den in hits:
    assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in xs), (xs,es)
print(dict(C), 'hits',hits)
```
