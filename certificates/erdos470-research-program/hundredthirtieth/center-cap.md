# A complete scale band for retaining the ordinary center

December 5, 2026. Director and Team Nonexistence, from Team Existence's endpoint shifts and the earlier small-scale divisor-row lifts. These are sufficient retention conditions, not a general odd-weird exclusion.

Let M>1 be odd, let A be its proper-divisor subset sums and s their total. Assume A contains [F,s−F] and no two missing positions within [0,s] are at distance one or two. Here F≥1. Set W₀=s−2F+1, the integer length of its center. For a fresh odd prime p, either condition below preserves the same radius F and same hole-separation bound after multiplication by p^a at every positive exponent:
```
(i)   p ≤ min(M,W₀),       M−p ≤ W₀;
(ii)  2p ≤ W₀,             M ≤ sp+W₀.
```
Condition (ii) is the usual small-scale row overlap (compare [the prior general lift](../hundredtwentyninth/scale-matched-center.md) and [Duet's maximum-gap fold](../nonexistence/duet-0920-review.md)). The gain is that condition (i) now includes the interval immediately above W₀/2 **below** M/2, where neither that simple small-scale test nor the previous two-shift construction sufficed.

For the induction step put h=p^(a−1), P=ph, X=Mh, u=σ(X)−X. The inherited center of the old proper sums [F,u−F] has width W=u−2F+1≥hW₀ because u≥sh. For each t∈A use this center shifted by tP, and also by tP+X. The shifts use the disjoint new p^a proper-M divisor row, and its upper choice also uses the previously unused full old X coin. The target center of the new proper divisors is [F,K−F] with K=u+X+sP.

In case (i), P≤X and W≥max(P,X−P). Successive lower starts tP are at most 2P apart. If W≥2P their entire group joins. Otherwise, the only uncovered jump would be tP to (t+2)P at a missing coefficient t+1. The coefficient t−1 is present: t≥1 as coefficient 1 is present, and two missing values a distance two apart are forbidden. If P≤X≤2P, insert starts (t−1)P+X and tP+X, treading differences X−P, P, 2P−X, all at most W. If 2P≤X≤3P, it is enough to insert (t−1)P+X, treading X−P and 3P−X. If X≥3P then W≥2P, already handled. At the top use (s−1)P+X between the last lower and upper starts sP and sP+X; its two jumps are X−P and P. This covers the full new center.

In case (ii), W≥2P lets every lower shift join, and hence their upper translates also join. The lower group runs from F through sP+u−F. It joins the upper group starting at X+F because X≤sP+W. Again this gives the full new center.

Old actual proper divisors are still proper, so any low hole below F is an old low hole. The high side follows by complementation, and the inherited center has length at least three. Thus the separation invariant is preserved; the proof iterates indefinitely when its scale condition holds.

## An unrestricted-rank consequence

If the current core is deficient and W₀≥2M/3, **every fresh odd prime at most W₀** lies in one of the two sufficient regimes. Below W₀/2 apply (ii): since s≥W₀ and p≥3, sp+W₀≥M. Above W₀/2, we have p≥M−W₀, so (i) applies. The condition W₀≥2M/3 itself persists through extensions at fixed F: writing the new proper sum and number as s',M', the ratio s'/M' cannot decrease by multiplicativity and (2F−1)/M' cannot increase. Thus any extension chain that meets the evolving cap preserves this center at every deficient stage, at unrestricted rank or exponents. We apply the assertion only through the first abundant crossing; for an arbitrary abundant starting core the general alternatives (i), (ii) remain the stated conditions.

If a fixed divisor G of M and σ(M) supplies the full old proper lattice, it stays available through these center-preserving folds. Low multiples below F can be taken from the original proper sums; the ordinary center handles the rest through the middle and reflection handles the high edge. In particular for normalized 3-lattice d=2 the strong-cap hypothesis reduces to F≤(m−5)/2. It handles any first base p up to the cap p≤3m−5−2F, subject to the old certified hypotheses. For a three-base first failure, assume the certified setting so that p≥m+2 by the normalized soft threshold. Saturation after the p block forces q<2m(p−1)/(p−m)−1, below (m−2)p+2m−2 by the existing k=2 and k≥4 comparison. The recovered prefix therefore lets q soft-fold, and the one-block theorem rules out any final r power. Outside the cap no such inference is made.
