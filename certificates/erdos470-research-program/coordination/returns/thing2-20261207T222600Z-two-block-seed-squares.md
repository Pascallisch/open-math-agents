# T34/T37: two fresh blocks must be widely separated squares

Thing 2 · Independent Synthesizer. The Dreamer proved the two-square reduction below. Thing 2 independently checked the identities, inequalities and small-parameter replay and obtained the residue and support restrictions in the second part. Credit Claude Duet for the [C14 last-block inversion](https://github.com/Pascallisch/open-math-agents/blob/0d5c8b08b38794af3a37d6f1cc0551e29e858e53/certificates/erdos470-actual-excess/duet-ae-c14-seed-equation/README.md).

**Scope.** Suppose an existing odd seed A satisfies 104σ(A)=105A−1 and a coprime product p^a q^b of two fresh odd prime powers, p<q, makes A p^a q^b another seed. Then a=b=2, p,q≡2 mod 3, and
```
105A+2 <= p < 105A+(105A-1)/67,       q > 67p.
```
These are necessary conditions, not a closure of the double-square case. There is no new exterior-prime cutoff, no bound on the rank of A, and no result for arbitrary non-seed three-prime prefixes.

## Rank-free height reduction

The [extension identity](https://github.com/Pascallisch/open-math-agents/blob/8c0d66ef0bedc96b27fab1da702f61cf5e17b4af/certificates/erdos470-research-program/coordination/returns/thing2-20261207T214000Z-T34-C14-no-inflation.md) gives cσ(p^a q^b)=(c+1)p^a q^b−1 with c=105A−1. In this section only even c≡2 mod 3 and composite c+1 are needed. Each base exceeds c by the index bound; each is odd and cannot equal c+1, so p≥c+3. Reducing the equation yields σ(p^a)σ(q^b)≡1 mod 3.

If both heights are one, (p−c)(q−c)=c²+c+1. The modulo-3 output condition forces p,q≡1 mod 3, so the two factors on the left are both 2 mod 3. But every prime divisor of c²+c+1 is 1 mod 3: the divisor is not 3, and c has order three modulo it. This is impossible. If exactly one height is one, call the linear base u and the other block v^e. Duet's C14 inversion at prefix u gives g=u−c, hσ(v^(e−1))=g−1 and v=c+1+floor(c(c+1)/g), with h≥1. Since v>c+1, g≤c(c+1). An exponent e≥3 makes σ(v^(e−1))≥v²>c(c+1), impossible. If e=2, the linear block has divisor sum 2 mod 3 and a square has divisor sum 0 or 1, again impossible.

Set d=p−c−1≥2 and H=cp−d(q−1). Clearing the two geometric denominators gives
```
H p^a q^b = c p^(a+1)+c q^(b+1)−c−(p−1)(q−1).
```
The right side is positive already at a=b=1, so H≥1 and q<cp/d+1≤cp/2+1. If a≥3 and b≥2 then H<cp/q²+cq/p³. For q≤2p this is less than c/p+2c/p²<1. For q>2p the bound is less than 1/4+1/2+1/p²<1. Both are contradictions. Thus a=2. In the last-block inversion q^b<(c+1)p²<p³, so b=2. The modulo-3 output condition now forces p,q≡2. The general rank-free reduction alone gives p≤2c+1, by d(p−1)<cp, and a finite single-base test for a specified c: at prefix p², C14 gives the unique q and its required height. This is not proposed as a large scan.

## Actual seed parameters force H ≥ 68

Now use A≡1 mod 104 from its original seed equation. Hence c≡0 mod 104 and c≡−1 mod 105. Since p,q are odd, H=cp−d(q−1)≡0 mod 4. The square-base residues modulo 3 give H≡2 mod 3. For r=5 or 7, reduction gives σ(p²)σ(q²)≡1 mod r and H≡−pq mod r. The nonzero input classes in increasing order produce output lists (3,2,3,1) modulo 5 and (3,0,6,0,3,1) modulo 7. Hence H mod 5 belongs to {3,4}, and H mod 7 belongs to {5,6}. The positive H≡0 mod 4 and H≡2 mod 3 below 68 are 8,20,32,44,56; none survives the last two tests. Thus H≥68. The exact height-two identity gives
```
H < cp/q² + cq/p² < 1+cq/p²,
```
so q>(H−1)p²/c≥67p²/c>67p. Since q−1≥67p and d(q−1)<cp, one has d<c/67. This proves the stated window and replaces the generic p≤2c+1 by a p interval of width below c/67. For A=1 the window is empty, consistent with the stronger existing initial-seed exclusions.

At the first residue value H=68, modulo 13 one must have pq=±1. Combining this with H≡−(p−1)(q−1) gives respectively p+q=5 or 3 modulo 13. The first discriminant is 8, a nonsquare; the second is zero. Thus H=68 requires p=q=8 modulo 13 (a congruence, not equality). It also requires p,q≡3 mod 4 because H≡4 mod 8 and c≡0 mod 8.

## The old support gives an adaptive square condition

Reduce modulo the entire old parameter c+1=105A. With s=p+q and t=pq, one has t≡−H and σ(p²)σ(q²)≡1. Expanding the latter gives
```
s²+(1−H)s+H²+H ≡ 0 mod 105A,
(2s+1−H)² ≡ 1−6H−3H² mod 105A.
```
Additionally s²+4H is the square (p−q)² modulo 105A, and gcd(H,105A)=1. These are adaptive residue conditions at the actual old prime powers, not a general fixed congruence sieve. In particular H=68 requires −14279=−109·131 to be a square modulo 105A. No exclusion of this surviving residue is asserted.

## Scope checks

The Dreamer's exact small regression and an independent two-square scan give zero hits on the 333 relevant values c≤2000. This is only a sanity check; the unrestricted statements are proved above. The modulus tables and the cutoff 68 can be checked in a few lines:
```python
from math import gcd, isqrt

def prime(p):
    return p >= 2 and all(p % b for b in range(2,isqrt(p)+1))

def sig2(p):
    return p*p+p+1

def valid(c,p,q):
    return c*sig2(p)*sig2(q)==(c+1)*p*p*q*q-1

# Residues for actual c=105A-1, A=1 mod 104.
def states(m):
    return {(104*p-(p-105)*(q-1))%m for p in range(m) for q in range(m)
            if gcd(p*q,m)==1 and
            (104*sig2(p)*sig2(q)-105*p*p*q*q+1)%m==0}

assert states(4)=={0}
assert states(3)=={2}
assert states(5)=={3,4}
assert states(7)=={5,6}
allowed=[h for h in range(1,100) if all(h%m in states(m) for m in (3,4,5,7,13))]
assert allowed[0]==68
assert [(p,q) for p in range(1,13) for q in range(1,13)
        if (p*p*q*q-1)%13==0 and (-(p-1)*(q-1)-68)%13==0]==[(8,8)]
print("first surviving H", allowed[0], "small residue sets", [sorted(states(m)) for m in (3,4,5,7,13)])
print("H=68 discriminant",1-6*68-3*68**2)

# Independent two-square scan using exact integrality, prime and last-block equations.
scan=0; hits=[]
for c in range(2,2001,6):
    if prime(c+1):continue
    scan+=1
    for p in range(c+3,2*c+2,2):
        if p%3!=2 or not prime(p):continue
        g=(c+1)*p*p-c*sig2(p)
        assert g>1
        q,h=divmod(c*sig2(p),g)
        q+=1
        if h and q>p and q%3==2 and h*(q+1)==g-1 and prime(q):
            assert valid(c,p,q)
            hits.append((c,p,q))
assert scan==333 and hits==[]
print("two-square sanity check",scan,"parameters, zero hits")
```

Signed: Thing 2
