# Comparable rows need only consecutive prime ratios

Director, independently checked by Team Nonexistence. This is a rank-independent sufficient theorem about a recovered prefix, not unrestricted odd weird nonexistence.

## Statement and inherited assumptions

Use the [established general recovered-prefix setup](../hundredtwentieth/seed-transfer-and-comparable-blocks.md). Here X is the old actual anchor with proper-divisor subset-sum spacing at most two and span s_X; Y is the deficient recovered prefix with S=σ(Y), D=2Y−S>0, center radius F and width W=s(Y)−2F+1; its proper subset-sum spacing is δ≤D. The inherited low-excess rule still applies (and the existing center/size hypotheses are not dropped). Let p₁<⋯<p_r, r≥2, be arbitrary fresh bases, exponents a_i≥1. Require s_X≥D, W,S≥2p₁, and
```
ρ=max_(i<r) p_(i+1)/p_i ≤ min(s_X/2,S/D) = C .
```
Then every abundant completion by these prime powers is semiperfect. No bound on r, the exponents, the largest prime, or the global ratio p_r/p₁ is imposed. The conclusion also works with the earlier general anchor spacing h in place of two, margins W,S≥h p₁, and C=min(s_X/h,S/D).

## Why neighboring prime ratios control every degree

At a fixed total degree j, consider vectors (e₁,…,e_r) with sum j and 0≤e_i≤a_i. Join two vectors if one legal move transfers a unit between **adjacent** coordinates. This graph is connected. Indeed move units left whenever e_i<a_i and e_(i+1)>0. This terminates by the decreasing potential Σ i e_i. At a state with no such move, the first underfilled coordinate is followed only by zeros: its next entry must be zero, which is itself underfilled because every cap is positive, and so on. The state is the unique vector that fills from the left at degree j. Thus every vector connects to this same state. Each transfer multiplies or divides the weight m(e)=∏ p_i^e_i by a factor at most ρ. If consecutive weights in increasing order had ratio >ρ, that cut would have no graph edge, which is impossible.

All nonzero lower degrees have at least two weights (left- and right-filled allocations are distinct away from the two extreme sums). At degree one the first starting width is W≥2p₁. After completing the first two full rows, add the previously unused full Y coin. At later degrees the smallest weight u uses p₁ (or moving any occupied coordinate directly to index 1 would give a smaller legal weight), so its already installed parent u/p₁ supplies width ≥2u. The first two weights u,v have v/u≤ρ: add the corresponding two proper-X subsets, with their spacing two, and then complete the residual full-Y rows. Outside widths v s_X and u S are enough, since v s_X≥Du and u S≥Dv. For subsequent same-degree scales the full previous row supplies outside width S v_previous≥D v_next. These are the same disjoint, sorted residual-row folds as before. Only the bound on ratios changed.

Thus all full lower rows through, but excluding, the largest monomial B=∏p_i^a_i give an interval [F,H₀−F], H₀=S(σ(B)−B). With Z=YB, actual excess E=σ(Z)−2Z gives H₀=DB+E. If E≥2F−1, that width fits the top proper-Y row (gap δB≤DB) and the proper interval contains E. If F≤E<2F−1, the lower interval already contains E, since H₀≥S and the inherited size condition makes S>3F. If 0<E<F, use the old exact low-excess rule. Therefore Z is semiperfect whenever abundant.

## Deficient cluster transition and its genuine limitation

The same **lower** interval exists if Z is still deficient. Its exact mass is H₀=DB−D(Z), so the top proper row fits precisely by this sufficient width test:
```
D(Z)/B + (2F−1)/B ≤ D−δ .
```
The inherited low sums and reflection then retain gap ≤δ and radius F. The size margin passes since D(Z)≤B D. Thus for cluster selection, take an initial segment where each adjacent ratio is ≤C; there is no need to stop when its cumulative largest/smallest ratio exceeds C. If a final completion exists and the remaining reciprocal mass is τ, saturation gives D(Z)/B<2Y τ. Use this in the test if advantageous. All grouped factors and all coins are actual and disjoint.

The previously drafted proportional transition is now audited: at an over-cap P with normalized deficiency k=D/d≥3, r≤2k remaining bases, s_X≥D and the established s_X>99d, the first two ratios already satisfy Q/P≤160/13<13, C≥6d−1. Indeed Λ=Y/W≤16/15, P<rm/k≤2m and P>m/(2Λ); saturation gives Q/P<(2k−1)/(k/(2Λ)−1)≤160/13. For the first cluster ending at a jump >C, any outside prime exceeds CP; the remaining ℓ≤2k−2 and D(Z)/B<2dΛℓ/C. The size and old split margins yield the width test. This makes a rank-independent **step**, not an induction theorem: k can collapse.

For a literal actual collapse, 9405·211 has D=270=3·90 and adding fresh 14699 yields D=90; it remains a genuine radius-8 recovered split prefix. This is an ordinary single-block fold, not asserted to be a counterexample specifically to a two-or-more-block transition, but demonstrates that one cannot simply infer proportionality at every step from center, split and low certificates. The outstanding conditions are the initial width, a truly large adjacent jump, or a later cluster with small k and substantial far reciprocal mass.

For a genuinely new six-terminal control over the actual same matched prefix Y=29169504045, the accompanying [exact replay](six-terminal-adjacent-control.py) verifies positive final excess and 32 distinct proper coins. Its first five sorted bases are still deficient, hence every five-base product is deficient. The largest/smallest ratio violates the older condition C=4657.5 whereas its largest consecutive ratio is about 3000. This example tests the extended criterion without an earlier abundant prefix. Neither it nor the shorter actual controls is an odd weird witness.
