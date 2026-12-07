# R355 — normalized lattice cores and the number of escaped prime blocks

Let A be odd deficient, and let h divide both A and σ(A). Work in units of h:
```text
a=A/h, S=σ(A)/h, s=S−a, d=2a−S.
```
The normalized proper sumset is the set of all t such that a subset of proper divisors of A sums to ht. The individual divisors in that subset need not be divisible by h. This set has endpoints 0,s and is invariant under reflection about s.

## All terminal powers under a complete lattice

If the normalized proper sumset contains [0,s], then **every abundant Aq^b, at every fresh odd prime q and every b≥1, is semiperfect.** No centered-core size, rank, or terminal-base condition remains.

First assume the immediate predecessor Aq^(b−1) is deficient. In normalized units its deficiency δ is a positive integer, and the actual excess is E'=σ(Aq^b)/h−2Aq^b/h=S−qδ, so 0<E'<S. For d=1 the two unscaled intervals [0,s] and [a,a+s] (optional coin A) join because a=s+1. They already cover E'. If d≥2, abundance and saturation give
```text
q d < 2a, so q < 2+2s/d ≤ s+2, and q ≤ s+1.
```
The proper-A q row therefore joins the initial normalized interval, from 0 through (q+1)s. Abundance also gives qs>(q−2)a≥a, so the whole-A coin fits, giving a right endpoint at least S. The physical coins of the two rows and A are disjoint and proper. Complementation makes the abundant extension semiperfect. For arbitrary actually abundant height b, take the first nondeficient power of q. If perfect, it is semiperfect directly; otherwise its predecessor is deficient and the argument applies. Scaling proper summands carries semiperfection to b. This is the standard upward persistence principle, not a new additional assumption.

## Partial lattice with only a size condition on the core

Suppose instead the normalized proper sumset contains [g,s−g], g≥1, and its maximum consecutive gap is Δ. If
```text
d≥2, a≥20gΔ, Aq^(b−1) deficient, and actual E≥h g,
```
then Aq^b is semiperfect at arbitrary rank and height. This is the normalized variant of R354.

Every identity in the R354 reflected middle proof holds in units of h, because h divides all the divisor sums of the coprime q-power extensions. The singleton correction uses the proper coin qh. In the repeated-height middle resonance, write L'=2a−qd=2u, R=σ(q^(b−2)); the forced equality gives a=u(1+2qR). Then hu|A and the correction coin qhu exists, with normalized residual u(q−2)(2R−1) inside [g,s−g]. Hence the same large-q thresholds hold: q≥2(d+g) for repeated height and q≥max(d+2g−1,ceil((d+3g−2)/(d−1))) for singleton height. No divisor parity argument in the reflection step changes after normalization, and this variant does not use absence of 2 in the normalized sumset.

The small-q proof with one optional row applies when qΔ≤W=s−2g+1, since the attained row sums have a gap at most qΔ in these units. Otherwise a≥20gΔ≥20g gives W>a/3−2g≥7a/30, so q>14g/3≥14/3 and q≥5. Abundance then improves W>3a/5−2g≥a/2. Therefore q>10g and d<2a/q<4Δ≤4g. These imply both large-q thresholds, completing the union.

The related earlier [centered terminal-window theorem](../hundredseventeenth/terminal-local-window.md) and [common-divisor gap argument](../seventyfifth/common-divisor-gap.md) are antecedents. Here the hypotheses are a normalized subset-sum center and a size test, not a large terminal base, a special integer seed or a prescribed relation between radius and deficiency.

## Arbitrarily many folded blocks and the escaped pair bound

The normalized center survives any coprime prime-power attachment r^e when
```text
rΔ≤s−2g+1,   rs≥a.
```
Use the rows of old proper divisors scaled by 1,r,...,r^e and then the old whole-core coins A,rA,...,r^(e−1)A. At each row, the available integer length before appending it is at least the previous scale times the initial length. After all proper rows it is at least r^e s≥a r^(e−1), so all of the added whole-core coins fit. The old lower fringe is preserved because old subsets are still available, and reflection in the new total h-multiple supplies the upper fringe. Thus the new center has the same g and no larger Δ. The normalized size and s/a can only increase. This gives a genuine arbitrary-number-of-intervening-blocks corollary: after any collection of qualifying folds, the final fresh prime is unrestricted by the fold threshold, by the partial size theorem if its hypotheses hold, or by the complete lattice theorem. The same proof at g=0 uses complete intervals and gap 1, so the complete-lattice property is preserved when r≤s+1 and rs≥a. In particular 3s≥a makes the second condition automatic for all odd r.

For an odd abundant extension A p^e q^f by two fresh distinct odd p<q both greater than s+1, if s≥4, then **d≤3**, independently of the lattice property. The maximal fractional abundance of the two blocks is bounded by the saturation at p=s+2,q=s+4. The positive numerator required for abundance is
```text
(2s+d)(s+2)(s+4)−2(s+d)(s+1)(s+3)
   =(4−d)s²+(10−2d)s+2d.
```
It is negative for d≥5 and s≥4. For d=4, the required tail index is (s+4)/(s+2). If p≥s+3, compare (s+3)(s+5)<(s+4)² to see the saturated tail is too small. Thus p=s+2, and s is odd since a=s+4 is odd. If q≥s+6, comparison with the required tail produces the numerator (s+2)²(s+6)−(s+1)(s+4)(s+5)=4−s≤0. Therefore q=s+4=a, which divides A, contradicting freshness. In every case finite heights only decrease the saturated factors.

Consequently for a least hypothetical odd weird extension over a full lattice with 3s≥a, fold the outside primes in increasing order up to the first that exceeds the current s+1. The resulting prefix remains deficient and has the same lattice property. There cannot be just one outside block left. If the new normalized s≥4 and d≥4, there cannot be just two. When d≤3, two large escaping bases remain a genuine open lane; no claim is made that every candidate admits a suitable initial lattice.

## Anchors and independent verification

The exact control A=675, h=5 has normalized d=22 and all 114 coefficients 0 through 113 attained, although the ordinary sumset misses 2. The abundant completion at q=11 has E=30=5+25. The partial-lattice control A=11907, h=21 has normalized center radius 7, maximal gap 2 and a=567≥20·7·2; its positive terminal completion at q=5 has E≥h g. This second example is a control for the one deficient direction, not a claim of strict primitivity in every direction. [Literal replays](normalized-lattice-controls.out).

Director derivation and exact controls. The First Abundance specialist independently audited normalization, both terminal arguments and the entire two-escape algebra. The novelty claimed is the stated combination and its scope, not the earlier centered-row or upward scaling methods.
