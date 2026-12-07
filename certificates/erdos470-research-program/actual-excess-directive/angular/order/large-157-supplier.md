# Divisor intervals with an arbitrarily large additional prime

Write U(X) for the subset sums of distinct positive divisors of X, including the empty sum. Let B=157^k with k≥1. For every prime r≥7 different from 157, and every h≥1, if B≥5r then

    [403r+560, 150B rʰ] ∩ ℤ ⊆ U(225 B rʰ).

There is no bound on r, h or k. At h=1, when r>σ(225B)+1, the same divisor set cannot represent a run of r consecutive integers: every attainable value is x+ry with 0≤x≤σ(225B), so residue σ(225B)+1 is absent. Since σ(225B)=403(157B−1)/156, the sufficient and necessary conditions on the scale of r for a run that long agree to within an absolute constant. This is a sharp order of growth for the interval method. A single target might still be attained outside that range.

## Two bands with gaps of at most two

Set V=U(225). Exact enumeration of nine small divisors gives the following. V has total maximum 403. Its part from 0 to 178 includes both endpoints, has maximum gap two, and each value there belongs to a pair of consecutive elements in V. Exactly 155 residues modulo 157 occur in V, and 95 residues occur at some a for which a+157 also belongs to V. These are fixed checks independent of r.

Let Bⱼ=157^j, Pⱼ=U(225Bⱼ), Sⱼ=403(157Bⱼ−1)/156. Within each of [0,178Bⱼ] and [Sⱼ−178Bⱼ,Sⱼ], the two endpoints are attained and the maximum gap between consecutive attained integers is at most two. The second band is the reflection of the first by complementation. For j=0 the assertion follows from V. For the induction, fix consecutive top digits u,u+1 of V. Each digit times 157Bⱼ translates both bands of Pⱼ. After subtracting u·157Bⱼ and measuring lengths in units of Bⱼ, the four bands start at 0,157,Sⱼ/Bⱼ−178,157+Sⱼ/Bⱼ−178, each with length 178. They overlap, since 403≤Sⱼ/Bⱼ<406. Their union therefore has gap at most two in integer units, and contains both extreme endpoints. In particular the hull from v·157Bⱼ to v·157Bⱼ+Sⱼ has gap at most two for either top digit v; its endpoints are attained using v. Each digit v in the lower part through 178 has such a consecutive neighbor. The successive v there differ by at most two and Sⱼ≥403Bⱼ>314Bⱼ, so their hulls overlap. This proves the claim at j+1. The digit at the new 157-exponent uses disjoint divisors from all the older digits.

## Filling every integer at the first r-level

Modulo 157, the set of 95 paired residues and the set of 155 residues from rV have sizes summing to more than 157, as r is invertible. Every desired residue thus has two representatives a+rb and a+157+rb with a,a+157,b in V. Both are at most 403(1+r). Put g=403(1+r)+157. For any W in [g,178B], subtract either representative of W modulo 157, then divide by 157. The two options are consecutive nonnegative integers within [0,178B/157]. One belongs to P_(k−1) by the gap-two result. This represents W using the r-free divisors of high 157-exponent, and the two low-157-exponent rows. The divisors r·157 times Div(225·157^(k−1)) are still available.

Translate the interval [g,178B] by those unused divisors' subset sums through 178rB. The shifts start at 0, end at 178rB and have maximum gap 314r. Since B≥5r and r≥7, 178B−g+1≥314r. The resulting interval reaches 178(1+r)B, in particular 150Br. This proves the first height.

For higher h, suppose [g,150B r^(h−1)] is available from all lower r-levels. The unused top level is rʰ times Div(225B), with subset sums through 178B rʰ and maximum gap at most 2rʰ on these chosen shifts. The preceding interval has at least that many integers. Indeed for h≥2, (150B−2r)r^(h−1)≥g−1 by B≥5r and r≥7. Its translates join, reaching at least 150B rʰ. This proves every height, with physical disjointness given by r-adic valuation. [Constructive replay](check-large-157-supplier.py) · [144 literal representations, including both endpoints](large-157-supplier.out)

## Consequence for the actual excess

Use the physical hypotheses and definitions A,A₀,A₁,B,C,D,L,q of the [repaired construction](extended-157-bank.md), retaining B≥4(q+1) and the distinctness conditions. Because the actual core K is a square, B≥157². The additional prime r∣A₀ may now be **any** prime satisfying r≤B/5. The coefficient bank above contains [g,g+99BC] since C/rʰ≤49/48, and g/(Brʰ)≤(403+560/7)/B≤483/B. Use the same disjoint moving weights as before and the same cutoff 99(q+1)BCσ(Pᵢ)+1 at every remaining input. The baseline divided by A₀B is at most

    (483/B)·(25/24)·(450/403).

This is below 3/100 when B≥157², and below 1/300 when B≥200000. The upper endpoint exceeds 18A₀B. Thus 0<L≤5.99A suffices throughout, and 0<L≤(6−1/900)A suffices at B≥200000. The earlier 36-prime result keeps its stronger target bound at its original B thresholds. The integer actually represented is W=(18−3L/A)A₀B, yielding the distinct proper-divisor representation of the same E through the existing complement identity. There is no assertion that every least odd weird candidate has this core, a prime in this range, or all remaining inputs below the moving cutoff.

Terra Nonexistence II discovered the gap-two bands, the paired-residue supply and the necessary missing-residue obstruction. The director combined these into a full interval using the unused high r-row, and then extended it one physical r-level at a time to obtain the linear scale condition at every height. Dot/Thing 1's correction of the original five-prime argument prompted this work. Her independent review covered that earlier repair; a separate review of the extension has been requested. Existence, Nonexistence II and the director retain their respective earlier contributions.

Nonexistence II independently reconstructed the linear transfer, including both endpoints, the disjoint top layers, and the true-target baseline. The director separately constructed and checked 144 literal distinct-divisor subsets at six prime bases. [Independent review](../../../first-abundance/actual-excess-ii/arbitrary-r-157-bank-review.md)
