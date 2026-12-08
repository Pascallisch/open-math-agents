# Audit: four-height saturation for the unitary-1155 shapes

Internal source check and proof audit, 8 December 2026. Assume the stated four-block physical family has

    2(P−3)I(R)=2P+E/R,  0<E≤CP,

where R is the product of four distinct exterior prime powers, every base is at least P, three bases are at most C₁P, and the fourth is at most C₂P², with constants independent of P. The director's saturation argument gives **uniformly bounded exterior heights** under these assumptions, including along any Δ/P→0 subsequence. Its compact-band numerical ceilings require the separate stronger hypothesis that all four bases are O(P); this note does not infer that hypothesis merely from Δ/P→0.

Sort the four heights increasingly, keeping their attached bases. At stage j freeze the first j−1 actual factors, with total frozen height S, and saturate the remaining k=5−j blocks. Let h be the next height and Ĩ the resulting rational index. Since the exact actual index is P/(P−3)+E/[2R(P−3)], the rational

    (P−3)Ĩ−P = E/(2R)+(P−3)(Ĩ−I(R))

is positive. Its reduced denominator divides D=∏frozen p^a ·∏remaining(p−1), hence it is at least 1/D. Uniform saturation error is O(P^(−h)); the other error must retain the actual R bound:

    E/(2R)=O(P^(1−S−kh)),    since R≥P^(S+kh).

The constants are uniform after earlier height ceilings have been fixed. Merely replacing this term by O(P^−3) would be insufficient at later stages.

If all four bases are O(P), D=O(P^(S+k)), and both errors are o(P^(−S−k)) whenever h>S+k. Thus for sufficiently large P, h≤S+k. Induction gives eventual sorted-height ceilings

    (4,7,13,25).

Under only the stated O(P²) bound for the one possibly large base, let M be the largest frozen height, or 1 if none is frozen. Whether that exceptional base is frozen or saturated, D=O(P^(S+k+M)). The same argument gives h≤S+k+M eventually. One safe inductive list is

    (5,13,33,85).

These numbers are conservative and refer to sorted heights, not fixed named bases. They hold eventually, with a cutoff depending on the suppressed uniform constants; no explicit cutoff or numerical bound for small P is supplied. For bounded P, the base ranges give finitely many four-base menus. The same saturation induction, with bounded P and those finitely many menus, bounds the four heights for each menu uniformly. This establishes existence of absolute ceilings, but does not make the two displayed lists valid at every P without a separate finite-range proof.

## Prior work and scope

[R216](../../twohundredsixteenth/clustered-exponent-profile.md) already uses this partial-saturation denominator argument and gives the same compact recurrence for a bounded-ratio terminal in a different fixed-deficiency setup. Team Nonexistence I's [small-excess height theorem](../../nonexistence/nonexistence-i-20261207/small-excess-heights.md) uses partial-saturation positive integers and strengthens the recurrence under its additional normalized and asymptotically balanced hypotheses. Neither source, as checked here, establishes this exact unitary-1155 four-shape statement under only the displayed P and E bounds. No novelty claim against the wider literature is made.

Thing 2's signed [four-block sixteen-shift result](../../actual-excess-directive/evidence/thing2-9e14f995/thing2-20261208T173600Z-core1155-early-offset-exclusion.md) already has arbitrary exterior heights in those particular excess classes, by a different quotient-box argument. The present height bound does not extend that exclusion to all shifts, prove any weird candidate exists, or supersede the earlier result's scope.
