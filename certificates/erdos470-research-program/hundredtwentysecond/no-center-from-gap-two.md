# Gap two does not force a bounded center, even at primitive abundance

5 December 2026. The director and Literature Scout independently found the basic `5·3^a` divisor recurrence. The director derived the exact center and the Bertrand-based strictly primitive and near-perfect extensions. The scout independently found a gap-preserving abundant extension. Team Nonexistence independently checked the claims in the accompanying audit.

Let `X(n)` be the subset sums of all distinct proper divisors of `n`, including 0 and `s(n)=σ(n)−n`. Write `Δ` for maximum spacing between neighboring elements of a finite sumset. A center of radius `F` means `[F,s(n)−F]⊂X(n)` with nonempty interval.

**Theorem.** There are strictly primitive abundant odd integers with least prime 3 and `Δ(X(n))=2` for which the smallest possible radius of a center is arbitrarily large (in particular, no fixed `F` works). There also exist deficient odd integers `M` with least prime 3, `Δ(X(M))=2`, and `D(M)/M→0`, with the same failure of every fixed radius. These `M` can be chosen as the predecessors of the exhibited strictly primitive abundant integers. The result does not refute a radius relative to `M` or its absolute deficiency, and makes no claim that an abundant extension is weird.

## Starting core and exact missing sums

Take `m_a=5·3^a` and `t=3^a`. For `a≥1`, the proper divisors in increasing order are `1,3,5,9,15,…,3^a,5·3^{a−1}`. The standard sorted-coin gap formula is `max_i(c_i−∑_{j<i}c_j)`. For `c_i=3^i` with `i≥1` the difference is `3−3^{i−1}`; for `c_i=5·3^{i−1}` it is `3−2·3^{i−1}`. Thus the exact gap is 2, attained between 1 and 3. Here `s_a=4t−3`, `σ(m_a)=9t−3`, `D(m_a)=t+3`.

Since the only proper divisors not divisible by 3 are 1 and 5, the exact recurrence is `X(m_a)={0,1,5,6}+3X(m_{a−1})`, where `X(5)={0,1}`. The sole residue-1 choice from the first digit set is 1. The nonrepresented sum 2 at `a=0` propagates by `u↦1+3u` to `(5t−1)/2`; reflection gives the missing value `H_a=(3t−5)/2`. In fact the smallest center radius is exactly `H_a+1`. At `a=1`, the interval is `[3,6]`. If `[F,C]` is the previous center, then `[3F+3,3C+3]` is covered: residue 1 by `1+3X`, residue 2 by `5+3X`, and residue 0 by `3X` or `6+3X` since `C−F≥1`. The new lower endpoint is `(3t−3)/2` and the upper endpoint is `(5t−3)/2`. The immediately preceding missing value shows exactness.

## Two gap-only transfer rules

For finite nonnegative sets `A,B` containing 0, `Δ(A+B)≤max(Δ(A),Δ(B)−max(A))`. Indeed the spans of the translates of `A` by increasing elements of `B` leave gaps of size at most the second expression when disjoint and otherwise interleave with gaps at most `Δ(A)`. Assume `Δ(X(m))=2`, put `s=s(m)`, `S=σ(m)`, `D=m−s`, and let `p` be a fresh odd prime.

1. If `D−2≤p≤s+2` and `2p≤S+2`, first form `A=X(m)+{0,p}+{0,m}`. It has gap at most 2, by `p≤s+2` and `m≤s+p+2`, and span `S+p`. Let `X₀` be the proper sums of `m` omitting the divisor 1. It has maximum gap at most 3, because `X(m)=X₀∪(1+X₀)` can fill at most the first interior integer of any gap in `X₀`. The remaining disjoint row has subset sums `pX₀`. In fact `X(mp)=A+pX₀`. Thus its gap is at most `max(2,3p−(S+p))=2`.
2. If `2p≤s+2` and `m≤(p+1)s+2`, first add `X(m)+pX(m)` (gap at most 2, span `(p+1)s`), then add optional divisor `m`. The same rule gives gap at most 2.

Both outcomes have exact gap 2 because the first positive proper divisors are still 1 and 3.

## Construction and strict primitivity

Fix `a≥2`, so `t≥9` and `H=H_a≥11`. Bertrand gives a prime `q` with `H<q<2H`. It is fresh and meets all inequalities of rule 1: `q≥H+1≥t+1=D−2`, `q<2H=3t−5≤s+2`, and `2q<6t−10≤S+2`. Start with `m_a q` and append consecutive larger primes until first abundance. At a subsequent step write `r` for the last appended prime and `p` for the next. Bertrand gives `p<2r`. The proper divisor `(m_a/3)r` of the current prefix `M` gives `s(M)≥(m_a/3)r≥5r`, so `2p≤s(M)+2`. Also `s(M)≥M/3` since `3|M`, and `p≥3`, so `M≤(p+1)s(M)+2`. Hence rule 2 applies throughout. Euler's divergence of the reciprocal prime sum guarantees the tail product `∏(1+1/p)` eventually crosses the abundance threshold. The old hole `H` is unchanged because every added prime exceeds `H`, and the only divisor of `m_a` that can become newly proper is `m_a>H`.

Let `P` be the last appended prime, `N=MP` the first abundant integer, and `M` the preceding prefix. It is strictly deficient. The initial `m_a` is deficient by formula. Every prefix containing an appended prime has at least two distinct primes to odd exponents (5 and q), hence `4|σ` but `2M≡2 mod 4`, so it cannot be perfect. Removing any one occurrence of an appended prime, or of 5, reduces the index by a factor at least `1+1/P`; the result is therefore at most `I(M)<2`. Removing one occurrence of 3 divides the index by

```
I(3^a)/I(3^{a−1}) = 1+2/[3(t−1)] ≥ 1+1/P,
```

since `P≥q≥H+1=3(t−1)/2`. This verifies strict deficiency of every maximal proper divisor and so of every proper divisor. Both `N` and `M` retain exact gap 2 and miss `H`. Also `0<D(M)/M<2/(P+1)` from abundance of `MP`, and `P>H→∞`. The missed values are genuinely interior for every fixed radius because `s(N)≥s(M)≥s(m_a)=4t−3` and `H` grows linearly with `t`. No candidate witness follows from these missing values: the actual excess need not equal one of them.

## Why the result changes the proof strategy

An argument that first obtains a small proper-subset-sum gap and then substitutes a universal center depending only on that gap cannot work, even if it also knows the least prime is 3, the final number is strictly primitive, or its predecessor is relatively close to perfection. The options left are a relative center bound, a restricted predecessor class involving further arithmetic, or a representation argument that targets the actual excess directly. The [carry-block test](center-free-carry-block.md) is one such conditional target-only route.

The [integer replay](replay.py) verifies core centers and two strictly primitive controls, `188955` and `2133740767545`. Their respective missing values 11 and 38 are not the actual excess. Explicit divisor sums for both actual excesses are included in [the output](replay.out), so both controls are semiperfect. The scout's [source review](bounded-gap-deep-hole.md) distinguishes the example from Birch's theorem for the unrestricted infinite `3^i5^j` semigroup and from the sufficient bounded-gap criterion of Chen–Fang–Hegyvári. No claim of priority over the published literature is made.
