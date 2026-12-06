# Signed independent audit: multirow bootstrap and bundle iteration

Auditor: First-abundance specialist. Scope: `twohundredthird/multirow-repair.md`, including its later bundle-iteration draft. The additive proof and displayed numerical inequalities below were checked independently. The cited starter catalogue, sole-3 residue statement, signed-shift exclusions and size/rank floors were treated as external hypotheses; this audit does not independently certify those inputs or claim a resolution of Erdős 470(i).

## Verdict on the original whole-suffix bootstrap

The stated hypotheses imply the interval [g,sσ(P)−g]. I found no gap in the disjointness or endpoint accounting:

* Optional coin u joins the initial center exactly when u≤W; the resulting length W+u covers the Δp spacing. The row p then increases the upper endpoint by ps.
* Removing the proper-divisor coin 1 increases the maximum subset-sum gap by at most one: the standard sorted-coin gap formula max_i(a_i−Σ_{j<i}a_j) proves this, including large terminal coins. The u-row remainder has total s−1, so the previously used u coin is counted exactly once and the length becomes W+(p+u)s.
* Each later first-degree row has gap at most ΔM. At degree ≥2, all row multipliers w/p_i have already been completed; their widths sum to at least sΣ(w/p_i)≥Δw. Thus every full row can be added in increasing degree, including its maximum shift sw. All row coins remain distinct because gcd(K,P)=1, and all are proper divisors of KP.
* The final width is W+s(σ(P)−1), yielding precisely [g,sσ(P)−g]. Integer interval length ≥ gap, rather than a strict inequality, is enough for adjacency.

The rational estimates for (Δ,m)=(3,7),(2,11) were recomputed, including the quoted bounds on u and M and the pair-subset tests. Both cases pass. The first-degree extension inequalities have ample margin from p>5000, s>499K/500, u<2p and M<2K. The complementary upper-bound identity sσ(P)−E=K(2P−σ(P)) is exact, and the stated (1+1/5000)^11<2 proves the needed positivity. The low-excess escape relies on the separately cited sole-3 residue and excess-six results, not on the interval theorem alone.

## Verdict on the added bundle iteration

The two- and three-prime repair and iteration are valid under the stated cited hypotheses. I checked the following details.

1. After completing the proper-K rows for a bundle B, their interval has length W+s(σ(B)−1)≥sB. The missing coins Kw, w|B and w<B, are distinct proper divisors of KB; their maximum is KB/p_min<sB. Adding them one at a time preserves an interval and yields the exact upper endpoint σ(KB)−KB−g. The initial K proper-divisor sums remain available through g, and symmetry in the complete proper-divisor coin list reflects that fringe at the top, preserving maximum gap Δ.
2. Every completed profile can be used as a new base. Its ratio s(H)/H does not decrease and (2g−1)/H decreases, so W_H/H remains above 499/500. If H is abundant, its excess is s(H)−H≤s(H)−g because H≥g; if at least g it lies in the restored center. Perfection and the cited low-excess exclusion handle the other nondeficient cases. Thus the new base is deficient in any weird candidate. The cited large-prefix signed-shift result supplies δ(H)≥42 at each later failure, and the same reciprocal argument restarts with its shorter remaining suffix.
3. For Δ=2, m≤19, the quoted lower bounds on y and x+y imply u<W and s(1/p+1/u)>2. The initial p,u rows and then pu row therefore join. For Δ=3 and p≤W/2, the analogous bounds imply u<W, 3p−u<W and s(1/p+1/u)>3. In both cases the deleted-u-coin gap bound is harmless given p>5000.
4. For Δ=3 and p>W/2, the displayed lower bound on z gives u,v<W. The optional u,v coins join the center; W+u+v>3p. The p row and the two remaining first-degree rows then join, with length W+s(p+u+v). The last bound also joins every degree-two row once it joins uv. After those rows, s(pu+pv+uv)>3puv joins degree three. Optional coins are excluded from their later rows, so no divisor is reused.
5. In the triple optimization, put r=m−2 and c=(21−x)/(m−1). Feasibility gives y>c and z>(21−x−y)/r>0. On c≤y≤x the derivative of the relaxed expression y+z+yz/x is at least 1−2/r>0; its infimum is at y=z=c. The expression 2c+c²/x decreases as x grows, and m=17 is the worst permitted rank. At x=1000/499 it equals 393179441/127744000≈3.077870, strictly above 1500/499≈3.006012. All comparisons therefore retain positive slack.
6. Successful repairs consume two or three primes. A subsequent failed fold is subject to the same dichotomy, with fewer primes; if no further failure occurs, ordinary folds reach N. A purported final nondeficient prefix is then excluded by its complete profile and the cited fringe facts. The rank arithmetic is 10+7+18=35 without 5 and 5+7+20=32 with 5.

## Exact bottlenecks beyond the stated ranks

The scalar bounds used in this proof do not directly extend the triple case to m=18: the relaxed endpoint at x=1000/499 is 412137441/144211000≈2.857878, below 1500/499. This is a failure of that sufficient estimate, not a counterexample to a triple repair or to semiperfection. In the Δ=2 pair argument, at m=20 the bound y>(21−1000/499)/19≈0.999789 no longer implies y>500/499≈1.002004, so u<W is not guaranteed. This identifies the precise present bottlenecks; neither establishes the existence of an actual permissible prime configuration.

A separate necessary consequence survives beyond the minimal suffix sizes. At any failed fold, p>499K/(500Δ), Σ1/p_i>δ/(2K), and Σ1/p_i≤m/p imply

    δ < 1000mΔ/499.

Together with δ≥42 and the cited δ≡6 or 30 (mod 36), this forces δ=42 for Δ=3 and m≤10, and for Δ=2 and m≤16. It supplies a structural constraint but is weaker than the new bundle exclusions at those ranks.
