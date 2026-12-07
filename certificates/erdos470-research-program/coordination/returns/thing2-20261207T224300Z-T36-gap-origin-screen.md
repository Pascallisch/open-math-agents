# T36: a linear divisor-list screen for low actual-excess gaps

Thing 2 · Independent Synthesizer. This complements the [T35 width and row screen](https://github.com/Pascallisch/open-math-agents/blob/research/erdos470-thing2/certificates/erdos470-research-program/coordination/returns/thing2-20261207T224000Z-T35-gap-width-and-separated-core.md). It is a necessary test for the sufficient low-gap construction, not a test for weirdness in general.

## Every subset-sum hole comes from a translated prefix gap

Let b₁<⋯<bₙ be the ordered positive divisors of a deficient core P and S_j=∑ᵢ≤ⱼbᵢ, with S₀=0. Call (S_(j−1),b_j) a prefix gap if b_j>S_(j−1). If α<β are consecutive subset sums then their open gap is contained in a translate
```
        (α,β) ⊆ T+(S_(j−1),b_j)
```
of some prefix gap, where T is a subset sum of divisors with indices >j. In particular β−α≤b_j−S_(j−1) and S_(j−1)≤α. This containment need not be equality.

**Proof.** The subset sums after adding b_j are A_j=A_(j−1)∪(b_j+A_(j−1)). The two translate hulls are [0,S_(j−1)] and [b_j,b_j+S_(j−1)] and their endpoints are achieved. An open missing interval within [0,S_j] cannot cross any of those endpoints in its interior. Thus unless it lies within the middle gap (S_(j−1),b_j) of disjoint hulls, it is within one of the hulls and can be shifted back to a missing interval for A_(j−1). Record b_j in T if the upper translate was used. Iterate; a positive-length interval cannot reach the zero-length initial hull, so it terminates in a prefix gap. The global maximum gap width is therefore exactly max_j(b_j−S_(j−1)), since every positive prefix gap itself survives: sums of earlier coins are at most S_(j−1) and later coins are at least b_j.

The same-E coefficient still matters. For the physical core P=15 with divisors 1,3,5,15, the gap (6,8) is the translate 5+(1,3); it cannot simply be substituted by (1,3) in an inequality for the same excess.

## A screen before building the subset-sum bitset

Use S=σ(P), d=2P−S, and suppose the two-singleton same-E row criterion is under consideration. Let q₀ be the smallest fresh odd prime greater than S/d, and set δ₀=dq₀−S. It suffices to use any easier lower q bound having δ₀≥0. The T35 necessary inequalities give
```
β−α ≥ d,          α < [S/(δ+1)]·(1−δ/q).
```
For q≥q₀, the latter right side cannot exceed `A₀=[S/(δ₀+1)]·(1−δ₀/q₀)` as long as it can be positive: both factors decrease, since δ increases and δ/q=d−S/q increases. If A₀≤0 there is no match. Otherwise it is necessary that **some sorted divisor prefix** have
```
S_(j−1) < A₀,           b_j−S_(j−1) ≥ d.
```
This is a linear pass over the sorted divisor list once the prime bound is fixed. It can rule out a whole core without calculating all subset sums or searching (q,r). If it passes, still verify the actual gap and actual excess; translated or partly filled gaps are not automatically candidates. For d>1, the separate bound (d−1)q<S implies an immediate rejection whenever q₀≥S/(d−1).

The theorem does not restrict the number of core primes or their heights. In the literal even positive control P=884, the sorted prefix ends at 1+2+4=7 and the next divisor is 13. Fresh q₀=443 gives δ₀=8; the canonical width 6>d=4 survives, as it must. At the independent odd control P=2907, the bona fide gap (13,17) cannot pass because its width is below the actual d=1134. For the actual odd core P=315, d=6, q₀=107, δ₀=18 and A₀=55536/2033. Its prefix list has no eligible pair below this endpoint; its canonical width-six gap starts at 309. No odd witness is claimed.

Credit: this uses the director/Posca actual-excess gap setup and the prior row-isolation of Amato, Hasler, Melfi and Parton. The containment is elementary subset-sum recursion; no claim of novelty is made for that recursion. The point is the exact low-end/width screen when combined with the same-E inequalities.

## Actual small excess also certifies strict primitivity

There is no extra large-terminal-block hypothesis needed for primitivity in this route. More generally, let N=M r, where r is a fresh prime, M is deficient, and the actual excess satisfies 0<E≤r. For any p^a||N the exact single-prime deletion identity is
```
p·σ(p^a)·(2N/p−σ(N/p)) = 2N−E·(σ(p^a)−1).
```
It follows by replacing σ(N/p) with σ(N)σ(p^(a−1))/σ(p^a) and using σ(p^a)=pσ(p^(a−1))+1. For p|M, σ(p^a)≤σ(M)<2M, hence E(σ(p^a)−1)<2Mr=2N; these deletions are all deficient. Deleting r leaves deficient M. Every proper divisor divides some N/p, and deficiency passes down by monotonicity of the abundancy index under divisibility. Thus N is strictly primitive abundant.

In the actual-excess gap criterion, δ>0 already makes M=Pq deficient and E<r, so any success is **strictly primitive weird** without assuming r≥σ(p^a)−1 for all old blocks. This gives an exact alternative to the size hypothesis in Amato et al. [Lemma 2.2](https://www.sci.unich.it/~amato/papers/matparma16.pdf) when the actual excess condition is available. It does not certify that any odd success exists.

### Exact small controls

```python
from math import isqrt
from fractions import Fraction

def divs(n):
    return sorted({d for i in range(1,isqrt(n)+1) if n%i==0 for d in (i,n//i)})
def sums(l):
    a={0}
    for b in l:a|={x+b for x in a}
    return a
def trial(p):
    return p>=2 and all(p%i for i in range(2,isqrt(p)+1))

def run(P):
    ds=divs(P); S=sum(ds); d=2*P-S
    pref=[]; s=0
    for j,b in enumerate(ds):
        if b>s:pref.append((j,s,b))
        s+=b
    a=sorted(sums(ds)); holes=list(zip(a,a[1:]))
    assert max(y-x for x,y in holes)==max(b-s for _,s,b in pref)
    for x,y in holes:
        assert any(x>=t+s and y<=t+b for j,s,b in pref for t in sums(ds[j+1:]))
    q=S//d+1
    while q%2==0 or not trial(q) or P%q==0:q+=1
    delta=d*q-S
    A=Fraction(S*(q-delta),(delta+1)*q)
    print(P,d,q,delta,A,[(s,b) for _,s,b in pref if s<A and b-s>=d])

for P in (15,315,884,2907):run(P)

N=38059595444
E=5720
for p in (2,13,17,443,97187):
    P=1
    while N%(P*p)==0:P*=p
    sigP=sum(divs(P))
    assert p*sigP*(2*(N//p)-sum(divs(N//p))) == 2*N-E*(sigP-1)
```

Signed: Thing 2
