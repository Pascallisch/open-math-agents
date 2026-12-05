# Proper-core-only row fold

Let C>1 be odd and composite, s=σ(C)−C, and let A_C be the subset sums of its proper divisors, with maximum gap Δ≥1. Let B=∏q_i^{a_i} be coprime to C, with distinct odd q1<⋯<qm, all a_i≥1, total exponent T=Σa_i. Pick any subset V of the fresh bases, and suppose the proper-C coins and bare coins q∈V have a subset-sum interval [A,s+Σ_{q∈V}q−A] of nonempty width. Assume its endpoint span W0 satisfies W0+1≥(Δ+1)q1, all adjacent base ratios are at most

    1+(s−1)/(Δ+1),

and (s−1)Σ_{q|B}1/q≥Δ. Then the subset sums of the proper-C divisors multiplied by every divisor of B include [A,sσ(B)−A]. No full-C coin at any scale is used.

Proof. Delete coin 1 from the proper-C coin set; its subset sums have max gap at most Δ+1 and total s−1. For a degree-one scale q∈V add this nonunit block; for q∉V add the full proper-C block, whose max gap is Δ and mass s. These are disjoint from the seed and from one another. Each block has gap at most Δ+1 and mass at least s−1. In increasing q order, the first joins by the initial width and each subsequent scale ratio is at most 1+(s−1)/(Δ+1). This completes all proper-C coins in degree one.

For degree j≥2, the cross-degree injection of cross-degree-reciprocal.md shows M_{j−1}≥u_j Σ1/q for the minimum degree-j scale u_j; completed previous rows contribute at least (s−1)M_{j−1}. Thus the first proper-C block joins since its gap is Δu_j. Sorted degree-j scales have adjacent ratios bounded by the maximum adjacent q-ratio: the bounded-composition graph is connected by adjacent transfers. After a block at scale v the width increases sv, sufficient for the next ratio because 1+(s−1)/(Δ+1)≤1+s/Δ. Repeat through degree T, including the top scale B. Every coin of the proper-C×divisor(B) set is now included exactly once. Its total is sσ(B), giving the claimed reflected endpoint.

Let p=P⁻(C), and additionally suppose all q_i≥p and pB is deficient. For the actual excess E=σ(C)σ(B)−2CB,

    sσ(B)−E=C(2B−σ(B))>2CB/(p+1).

The seed interval implies A≤(s+Σ_{q∈V}q)/2≤(C+B)/2, since a product of distinct odd primes is at least their sum. As C is composite, C≥p²; B≥p, even if B is a single prime to exponent one. Thus (p+1)(1/C+1/B)≤(p+1)²/p²<4, and 2CB/(p+1)>(C+B)/2≥A. Consequently E≥A implies E lies in the folded interval and N is semiperfect.

For a least odd weird N with C unitary and composite, p=P⁻(C)=P⁻(N), the proper divisor pB is deficient: if nondeficient, it is perfect or abundant semiperfect by minimality, and semiperfection lifts under divisibility to N. More generally the same upper bound holds whenever the stated pB deficiency is established independently. The criterion is conditional on the seed interval, ratio and reciprocal mass; it does not settle E<A or arbitrary tails.

## Completion of the intermediate and restart

Under the inherited unitary hypotheses, composite C, p=P⁻(C), and q_i≥p, the above proper-only interval has width L=sσ(B)−2A+1. It can be extended by every previously unused coin Cv for v|B, v<B. If Ω(B)≥2 then σ(B)≥B+1+Σ_{q∈V}q, because those displayed divisors are distinct; the seed interval yields 2A≤s+Σ_{q∈V}q. Hence L≥sB≥CB/q1, since the proper divisor C/p ensures s≥C/p and q1≥p. Every coin Cv is at most CB/q1, so all can be added in any order. If B=q is a single prime to exponent one, then L≥(s−1)q+1≥C: the distinct proper divisors 1 and C/p imply s≥C/p+1. Again the only missing coin C fits. These Cv are disjoint from all proper-C rows by gcd(C,B)=1, and CB itself is not added.

The result is the complete proper-divisor interval [A,σ(CB)−CB−A]. This completion does not assume pB deficient. If CB is deficient, the interval can serve as a certified center in a later restart; any new requirement on the maximum gap of its full or proper subset sums must still be checked, as center retention alone does not prove the old Δ persists. For abundant CB, E≥A is sufficient provided CB≥A; the original seed bound gives A≤(C+B)/2<CB.
