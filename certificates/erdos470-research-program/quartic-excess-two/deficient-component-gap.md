# The relative deficiency after retaining a cofactor

Let n=H∏pᵢ^aᵢ be an odd deficient positive integer, with s≥1 distinct fresh odd primes, and put D=den(σ(H)/H) in lowest terms. Then

    2−σ(n)/n ≥ (9sD)^(-Λ),       Λ=∏min(aᵢ+1,4).

The cofactor H may have arbitrarily many primes. This is a quantitative form of the bounded-rank saturation method of Dickson. The director previously used an analogous event bound at primitive odd abundance. Pollack's corrected paper gives the compactness and index continuity that yield a qualitative version. Team Existence derived the retained-denominator estimate when investigating the coefficient-48 raw deficient equation. The literature scout independently checked the event argument on the odd-square even-numerator subset and identified the published compactness source. [Dickson](https://doi.org/10.2307/2370405) · [Pollack, corrected paper, property (i)](https://www.pollack-math.net/dickson-fixed.pdf) · [Pollack’s erratum](https://www.pollack-math.net/dickson-errata.pdf)

Start with the index σ(H)/H. For a=1 or 2 attach the full factor σ(p^a)/p^a at height p, with denominator multiplier ≤p^a. For a≥3 attach p/(p−1) at height p, then multiply by 1−p^(-a−1) at height p^(a+1). Sort all heights increasingly, keeping the two events of a single component in this order. Each latter event has denominator multiplier no greater than its height. The intermediate product contains fully attached blocks, saturated blocks and omitted blocks.

Every intermediate index differs from 2. If at least one base remains saturated, take the largest such prime q. In the natural expression for the index its numerator is divisible by q. Its denominator is not divisible by q, since finite prime powers are on distinct bases, and the saturated denominators are p−1 for p≤q. Thus equality to 2 is impossible. Without saturated bases the intermediate index is the index of a divisor of deficient n and is strictly below 2.

Every intermediate index is less than 3. Its ratio to I(n) is bounded by the product of (1−p^(-a−1))^(-1) at saturated bases, which is at most ∏_{j≥3}(1−j^(-2))^(-1)=3/2 by telescoping. An increase at height u=p has size less than 3/(u−1)≤(9/2)/u. A decrease at height u=p^(a+1) has size less than 3/u. There are at most s increases and s decreases. Consequently, if the next height is X, the difference between the current and final indices has absolute value less than 9s/(2X), by bounding each sign separately.

Give each event a weight w equal to a at an exact low block and 1 at each event of a high block. After any initial sequence set B=D∏u^w over that sequence and W=9sB. The current reduced denominator is ≤B. Its distance from 2 is therefore at least 1/B. If the next X≥W, the final index has distance at least 1/(2B), which is ≥1/W. Otherwise replace W by WX^w≤W^(w+1). When no event remains the exact distance is ≥1/B. The product of the exponents w+1 over all events is exactly Λ, proving the bound.

For the raw equation U²=T+5, 3σ(T)=6T−8U+18, T odd and U≥3, one has 0<2−I(T)<3/√T. Removing *any* s whole prime powers leaves

    T < 9(9sD)^(2Λ) ≤ 9(9sH)^(2·4^s).

In particular this enforces a fixed positive fraction of the logarithmic height outside any prescribed number of components, without an input-rank cap or any primality assumption on the three linear supplier forms. The separate two-component argument improves the exponent to 22 in the specified raw square-cofactor case and to 89/8 in the character-filtered witness construction. [Two-terminal bounds and controls](quartic48-two-terminals.md)

## A separate parity and coprimality proof

For an odd-square core and k free even prime powers, the same bounded-order events have odd reduced numerator at every intermediate stage. Thus they avoid every rational with even reduced numerator. If I(Y)<2 the same tail constants give |I(Y)−c/f|≥(9k f D)^(-Λ), even c, (c,f)=1. This applies, for example, at 2 and at 2(t−1)/t. The strict inequality I(Y)<2 in this version just bounds intermediate indices by three. Without it, 3 can instead be replaced by (3/2)I(H)(3/2)^k. The parity hypothesis on the target matters, since I(3^(2j)) tends to 3/2.

Furthermore in the raw quartic equation gcd(T,σ(T))=1. An odd common prime would imply U²≡5 and 4U≡9, contradicting 81−80=1. If T=Yt^b, (t,Y)=1, this ensures that t divides no finite σ block of Y. With any subset of blocks saturated it cannot divide the approximant's numerator either. Thus every approximant also avoids R_b=2t^b/σ(t^b), whose reduced numerator is divisible by t. Applying the resulting gaps successively at 2, 2(t−1)/t and R_b bounds t, then t^b, then T from a retained cofactor and a count of free even blocks. The one-pass deficient argument above has better constants and bypasses t entirely.

## The full odd weirdness domain

In the same notation, every odd n with no perfect divisor satisfies

    |σ(n)/n−2| ≥ (9sD)^(-Λ).

Indeed a distance at least 1/2 already suffices. Otherwise I(n)<5/2. Since only exponents at least three ever have a saturated intermediate stage, each anchor is at most (5/2)∏_{j≥3}(1−j^(-4))^(-1)<3. To check the last inequality, ∑_{j≥3}j^(-4)<∫₂^∞ x^(-4)dx=1/24 and ∏(1−x_j)≥1−∑x_j. A fully finite anchor represents the index of an actual divisor of n; such an anchor still differs from 2 by hypothesis. The same recurrence now applies on both sides. In fact, the only obstruction to this argument is a perfect divisor containing H together with a subset of the selected components at their full exponents.

Any perfect divisor makes its positive multiples semiperfect by scaling the divisor representation. The signed gap therefore applies to all odd weird n, even when n has an abundant proper divisor. It gives a lower bound on relative positive excess, separate from the primitive upper bounds in the joint research program.
