# A uniform near-cap spacing theorem and exact old-fringe criterion

This replaces the fixed-core 906465 carry-graph check by a general theorem. Director, building on Claude Duet's near-cap computation and the independently checked repeated-layer graph. Team Nonexistence independently verified the digit rules, all-height proof, old-fringe iff and exact anchor formula, and separately confirmed the height-one and height-two anchor formula on H=585. It applies without fixing the rank, size or prime exponents of the old core. It does not prove that every later prefix is in the theorem's band.

Let H>1 be deficient, set s=σ(H)−H, M=H+s, and let P be the subset sums of its distinct proper divisors. In [0,s], assume the holes are separated by more than d, that P contains [0,d−1], and that it contains [F,s−F], where 2≤d≤F. Thus, by reflection, the holes are a set Z⊆[d,F−1] and its reflection s−Z. Let q be a fresh prime satisfying

    (M+2F)/3 ≤ q ≤ min(s,H−2F).

Then the proper-divisor subset sums of Hq^k have holes separated by more than d for *all* k≥1. In the most useful case d=2, the [0,d−1] condition is automatic. Only H must be deficient; no deficiency assumption at the new height is used.

More precisely, put δ=s−q. The old fringe Z is preserved **exactly** at every positive height, as the entire set of low holes together with their reflections at the new proper-divisor sum, if and only if

    δ ≥ max Z  and  δ ∉ Z+Z,

where we use max ∅=0. If either condition fails, at every positive height there is a new low hole q+c with c∈Z, spelled out below.

## Digit sets

Write α=H−q, so α>δ≥0, α≥2F and q−α−δ≥2F. Put Y=P∪(H+P). Every element of Y lies below 3q; hence each digit c∈[0,q−1] has representations c+jq with j=0,1,2. Let J(c) be the set of such j. In the following rules the tests involving Z are exact:

- j=0 is present iff c is in neither Z nor s−Z.
- j=1 for c≤δ is present iff δ−c∉Z; it is absent for δ<c<α; for c≥α it is present iff c−α∉Z.
- j=2 for c≤α+δ is present iff α+δ−c∉Z; it is absent for c>α+δ.

The intervals that justify the rules are [0,s] and H+[0,s]. For the j=1 lower copy q+c≥F, and for the upper copy c−α≤s−F. For j=2, c+2q>s, while c+2q−H=q−α+c≥F, so only the upper copy can apply. The assumptions exclude contributions from any other copy.

If j=0 is missing at a low residue c∈Z then j=2 is present: α+δ−c≥F+1. If it is missing at a high residue s−c∈Z then j=1 is present, j=2 is absent, and c−α≥F. Thus J(c) is never empty. The residues where J(c) is the singleton {2} are a subset of Z, and those where J(c) is {1} a subset of s−Z. The residues where it is {0} belong to the union of the two sets

    {α+δ−z : z∈Z and z>δ},      {α+z : z∈Z}.

Indeed, for c<α the absence of j=2 forces α+δ−c∈Z. For c≥α the absence of j=1 forces c−α∈Z. Each set is more than d separated, and the cross distances are at least d+1 because the left set lies below α and the right starts at α+d. Thus **each singleton class is separated by more than d**, and for c<d both j=0 and j=2 are present.

## Lifting arbitrary heights

Use the exact recurrence P_k=Y+qP_(k−1), where P_0=P and S_k=M+qS_(k−1) is the proper-divisor sum, S_0=s. Suppose by induction holes of P_(k−1) are more than d separated. Two targets at distance ≤d within the same quotient v in [2,S_(k−1)] have at least two distinct options v−j between them. Those two options are at distance at most 2≤d and cannot both be missing from P_(k−1). At a wrap from v to v+1, the second residue is <d and gives the two options v+1 and v−1. If v≥1 and v+1≤S_(k−1), they are both valid and cannot both be missing. If the wrap is from 0 to 1 then the second residue uses j=0 and coefficient 1.

For quotient zero the holes are simply old holes restricted to [0,q−1]. For quotient one both coefficients 0 and 1 are in P_(k−1), so a hole requires j=0 and j=1 both absent. Such residues are a subset of Z, since at a high residue with j=0 absent, j=1 is present. These low blocks therefore have the same internal separation. To cover every pair, reflect if needed so x≤S_k/2 for the smaller target. Then x+d≤S_k/2+d<q(S_(k−1)+1), since M+2d≤3q, S_(k−1)≥q and q≥3. Both quotient coordinates are among the valid blocks. This completes the induction without a rank or height cutoff.

## When no new holes appear

A new missing sum in quotient one is unavoidable if there is z∈Z with z>δ, or if δ is a sum z+z' of members of Z. Indeed c=z is a hole of the j=0 option. It is also a hole or outside the j=1 option, and j=2 cannot be used at quotient one. The point q+z is below the midpoint and lies outside Z. This proves necessity at every k.

Conversely, assume δ≥max Z and δ∉Z+Z. There are no high c in [0,q−1] with s−c∈Z. A missing j=0 at c∈Z never forces singleton {2}, because j=1 is present. The left singleton-{0} set is empty. The right candidate c=α+z obeys z≤δ, where absence of j=2 would require δ−z∈Z, again impossible. Thus every residue has at least two options. Quotient zero has exactly the old Z, quotient one has no holes, and every valid interior quotient has full coverage. Reflection gives exactly Z∪(S_k−Z). This also proves that the old center parameter F and precise low fringe can be used in a subsequent induction step.

For H=906465 and F=92 the band is 564542≤q≤786975. The exact cap-edge criterion depends only on eight old holes, not a new subset-sum search. It recovers the five previously certified over-cap primes with unaltered holes; it explains the first failure q=786829 by δ=146=73+73. At q=786887 one has δ=88<91. These failures still satisfy 3-separation at all heights. The theorem does not yet bound useful replacement anchors in every case where the exact old fringe changes.

## Exact replacement anchor when the fringe changes

This band also has an explicit optimal replacement anchor, even at unbounded height. Define the singleton digit sets K_j={c∈[0,q−1]: J(c)={j}}. Put h=max Z (or 0 when Z is empty). The unchanged-fringe case above has the same largest low hole h, if any. Otherwise define

    B = { z∈Z : z>δ or δ−z∈Z },     b = max B.

Then B is nonempty, K_2=B, and the largest low missing sum at height k is exactly

    h_k = q^k h + (2q+b)(q^k−1)/(q−1).

Consequently h_k+1 is an explicit replacement for the center parameter at that height. In particular, the quantity scales comparably to q^k, not to an unrestricted envelope. The expression requires *only* the previous low hole set of H, not a search on Hq^k.

To prove this, first set A_0=F and A_k=q(A_(k−1)+2). These are crude center parameters. Indeed W_0=s−2F≥4, since q≥4F; and W_k=S_k−2A_k=q(W_(k−1)−4)+M≥4. If the previous center is covered, any quotient v∈[A_(k−1)+2,S_(k−1)−A_(k−1)] is covered with every residue, because each J(c) is nonempty. The resulting interval starts at A_k and reaches the discrete midpoint, as q(W_(k−1)+2)≥M+1. Reflection proves the asserted center. This also shows q(S_(k−1)−A_(k−1)+1)>S_k/2.

Now for an interior quotient v≥2 in the lower half, a hole is exactly an integer qv+c with J(c) a singleton {j} and with v−j an old hole. Two or more choices cannot fail simultaneously by the already proved spacing. Upper old holes are greater than S_(k−1)−A_(k−1), so would put x above the new midpoint by the preceding inequality. Conversely, every lower old hole y together with c∈K_j and y+j≥2 gives a missing sum x=q(y+j)+c, below A_k since y<A_(k−1). Thus in the lower half the only other possibilities are the quotient-zero old holes below q and the quotient-one residues q+B.

In a changing-fringe case all the heights still have h_(k−1)≥h≥d≥2, because Z remains missing below q. The maximum contribution from all interior options is attained at y=h_(k−1), j=2, c=b; this dominates quotient zero and one. This proves h_k=q h_(k−1)+2q+b and hence the closed form. The exact anchor does not, on its own, prove that the next fresh prime lies in this band, or handle a jump past the previous s.

## Exact prime-side boundary for the seed 906465

Combine this with the [existing whole-cap theorem](../hundredthirtieth/center-cap.md), which here applies to every fresh prime q≤786792 since 786792≥2H/3. Its band and the new [564542,786975] band overlap. Thus for **every** fresh prime q≤786975, all missing proper-divisor sums of 906465·q^k are 3-separated at all k≥1. This covers 62,978 prime bases, excluding the five factors of H. For q>s, the first possible prime is 786979 because s+1 is even and s+2=173·4549. Then s+1 and s+2 are below both H and q, and exceed the total proper-divisor sum of H. Neither can be represented at any k. Hence 786975 is the exact boundary between the two regimes for this seed, with no prime or exponent restriction in the conclusion apart from q∤H. This classification uses the prior whole-cap theorem below its cap, not a new exhaustive search.

## A changing-core invariant through the repaired band

Write D=H−s and take d=2. If D≥2F+6 before an in-band step, it remains at least 2F'+6 after every height, where F'=F in the unchanged case and F'=h_k+1 in the changing case. Also (s'−2F')/H' is nondecreasing. Here H'=Hq^k, s'=s q^k+M L, D'=D q^k−M L and L=(q^k−1)/(q−1).

In the changing case, F'≤(F−1)q^k+(2q+b)L+1. Since b≤F−1 and 2q+2F≤M≤3q−2F, this gives

    s'−2F' ≥ q^k(s−2F+2)−2(q−1)L−2 = q^k(s−2F),
    D'−2F' ≥ 8q^k−(7q−2)L−2 = 6+(q−6)L ≥ 6.

In the unchanged case s'≥q^k s, F'=F and D'≥D because (q−1)D≥M. These inequalities prove both assertions. In particular, if s−2F≥2H/3 as well as D≥2F+6, then the old cap and the newly repaired band overlap and cover *all* fresh q≤s. Indeed, the two hypotheses give 4F+6≤H/3, which implies H≤2s−8F+6. The latter is exactly (M+2F)/3≤(s−2F+1)+1. The old whole-cap theorem handles q≤s−2F+1, while q above this cap and at most s satisfies the new band hypotheses. Every repaired step itself preserves the two invariant inequalities. An old-cap step preserves the normalized center, but its actual deficiency can fall below the margin or cross abundance. Beyond-s jumps and such low-deficiency transitions are not eliminated.
