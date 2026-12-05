# Closing a terminal crossing by repairing the old lattice seam

December 5, 2026. Director synthesis from Team Nonexistence's low-target repair and the team's earlier exact terminal-power recurrence. This gives a sufficient condition at arbitrary rank and arbitrary fresh-prime exponents.

Suppose M>1 is deficient and complete on the G-lattice, with m=M/G, normalized deficiency d=(2M−σ(M))/G>0 and normalized full sum S=2m−d. Assume the ordinary proper-divisor sums contain [F,G(m−d)−F], where F≥0. Choose a fresh prime r with

```
G(d−1)+F ≤ r ≤ G(m−d+1)−F.
```

The full old divisors already represent the G-lattice digits [0,m−d] and [m,S], where the latter use the old full M coin. For an omitted intermediate digit e∈[m−d+1,m−1], the displayed band gives F≤Ge−r≤G(m−d)−F. Use its ordinary proper subset plus the independent r coin. Thus all digits G[0,S] are represented by full M divisors and the one coin r. This is stronger than checking only the missing targets below the least fresh prime.

Let X=M ∏pᵢ^aᵢ be deficient, with distinct fresh primes pᵢ all different from r. Before r, build a sequence of normalized interval lengths using h₀=S, hᵢ=hᵢ₋₁ σ(pᵢ^aᵢ), and require only pᵢ≤hᵢ₋₁+1. For every row w=∏pᵢ^jᵢ, independently use its full old M divisors and its single repair coin rw. Different rows have disjoint divisors by unique factorization, and rw is proper in Xr because M>1. Full old-row divisors are also proper. The full digits [0,S] scale and fold at each new pᵢ by the stated interval inequality; for all powers it is the same geometric-sum overlap proof as in the [original lattice fold](../hundredtwentyfifth/lattice-fold.md). Thus every multiple of G from zero to σ(X) is a proper-divisor subset sum of Xr.

At the first abundant exponent c on r, multiplicativity gives the exact recurrence
```
E(Xr^c)=r E(Xr^(c−1))+σ(X) ≤ σ(X).
```
Equality would mean a perfect preceding exponent, which already implies semiperfection of every multiple. Otherwise the positive excess is strictly less than σ(X). Both X and σ(X) remain divisible by G. The proper subset certificate from Xr represents E(Xr^c), so the first abundant number and every extension at a higher r exponent are semiperfect.

## Application to three-base first failures at d=4

In the hypotheses of the [three-base reduction](three-base-d6.md), let d=4 and let p<q<r be the three fresh bases. Abundance forces p<3m/2−2 by three-base saturation. Since p≥m−2 and p/(p−1) decreases with p, the maximal one-base saturated ratio divided by two is at most
```
(m−2)^2/[m(m−3)]=1−(m−4)/[m(m−3)].
```
The two remaining factors satisfy q/(q−1)·r/(r−1)≤(q+1)/(q−1). Abundance therefore gives q<2m+1+8/(m−4). The fold inequalities p≤S+1 and q≤S σ(p^a)+1 follow, for m≥9, S=2m−4≥14, and p≥m−2. Every two-base precursor X=Mp^a q^b is strictly deficient by the earlier d=4 two-base saturation obstruction: its index divided by two is at most 1−(m−8)/[m(m−3)(m+1)]. It follows that **every exponent vector is semiperfect whenever it is abundant and the last prime r lies in the band**. In the G=3 case the band is [9+F,3m−9−F]. The proof gives no exclusion for r beyond that band or for precursors without the stated ordinary center.

At least quantitatively, without any ordinary center the same two-base saturation numerator yields r<m(m−3)(m+1)/(m−8): the last saturated index could not otherwise reach two. A quadratic scale remains outside the linear repair band, requiring an additional geometric or arithmetic argument.

## Reordering the crossing closes the certified d=4 branch

Instead of requiring the largest prime r to repair the seam, use the **middle** prime q. Assume G=3, m≥17 and F≤m−10. Then q≥m and q<2m+1+8/(m−4) imply q≤2m+1 by oddness. Consequently q belongs to [9+F,3m−9−F]. By the universal pair-deficiency bound above, the reordered precursor X=Mp^a r^c is still deficient, at every pair of exponents. And the upper bound for r is at most (2m−4)(m−1)+1, since after clearing m−8 the difference is
```
m³−20m²+56m−40 = 45+243t+31t²+t³,  t=m−17 ≥0.
```
Thus the interval folds in order p,r: p≤S+1 and r≤S σ(p^a)+1 follow from p≥m−2 and a≥1. Apply the terminal crossing theorem with q as the last prime. **In this subclass, all abundant d=4 three-base completions are semiperfect for arbitrary exponents on all three bases**, even with a quadratically larger r. The order here is a choice in the proof, not an assumption about the way the original candidate was generated.

For the certified descendants of 5·3^a after at least one nontrivial safe fold, the old center radius F=(3·3^a−3)/2 is retained, m≥7·5·3^(a−1) and a≥3. In particular m≥17 and F≤m−10. Therefore exactly-three-base first failure in that subclass can now have only normalized deficiency two. Pure seeds 5·3^a with this range of a already have d=3^(a−1)+1≥10, excluded by three-base saturation. This is a rank-independent row construction, but using it to exclude three-base first failures is not a guarantee for arbitrary remaining support size.
