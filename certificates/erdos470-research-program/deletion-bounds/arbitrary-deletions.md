# A bound after removing any specified number of prime powers

Let N be an odd primitive abundant integer, so every proper divisor is deficient. Remove any t≥1 whole prime powers Pᵢ=pᵢ^eᵢ and call the remaining integer C. Set A/X=σ(C)/C in lowest terms. Then

    ∏ Pᵢ ≤ (8tX)^(4ᵗ−2ᵗ).

In particular each specified collection of removed powers of a least odd weird integer is bounded using only its count and the reduced denominator of the complement. There is no restriction on the number of primes remaining in C. For t=2 the [cubic cancellation](two-deletions.md) gives the sharper exponent eight. The statement also applies when every N/pᵢ is deficient, even if other deletions are nondeficient.

Form a list of 2t positive integers containing both pᵢ and Pᵢ, and sort it with pᵢ before Pᵢ in a tie from exponent one. Let a prefix of this list be known and m be the smallest remaining entry. Approximate the abundancy by the rational number R obtained as follows. Start at A/X. For a completed prime power use its exact factor σ(Pᵢ)/Pᵢ. For a prime seen without its full power use pᵢ/(pᵢ−1). For an unseen prime use one. A denominator of R is at most X times the product of the entries already seen. Call this bound B.

In each such incomplete prefix, R≠2. If there are any factors pᵢ/(pᵢ−1), take the largest prime h among them. In a putative equality to two, h divides the numerator, while it divides neither 2X, any completed prime power, nor any of the denominators pᵢ−1 in the saturated group. Here X divides C and all removed primes are odd and fresh. If the saturated group is empty, R is the abundancy of a divisor missing at least one designated block. It is at most the abundancy of that immediate deletion, hence strictly below two. It follows that |R−2|≥1/B.

Pick any unfinished full power Pⱼ and compare R with the abundancies of N and N/pⱼ. In both comparisons each approximated factor differs by a multiplicative ratio in [1−1/m,(1−1/m)⁻¹]. For a known prime with unfinished power the relative error in replacing its factor by saturation is at most 1/Pᵢ, even if its exponent is lowered for the deletion. For an unseen prime use 1≤σ(pᵃ)/pᵃ≤p/(p−1), valid also at exponent zero. The two actual abundancies straddle two. Therefore

    2(1−1/m)ᵗ < R < 2(1−1/m)⁻ᵗ.

If m>8tB, then (1−1/m)ᵗ≥1−t/m and 2t/(m−t)<1/B, contradicting the rational separation. Thus the next entry is at most 8tX times the product of the earlier entries. Put H=8tX. By induction entry j is at most H^(2^(j−1)), by the preceding product inequality. Only t entries are the designated full powers. Their total exponent in this estimate is at most the sum of the last t weights, 2^t+⋯+2^(2t−1)=4^t−2^t. This proves the assertion.

The literature scout sharpened the last step by counting just the t designated slots. This director argument is a quantitative version of the fixed-rank finiteness method for primitive abundant numbers. It uses the reduced abundancy of the retained divisor. Cohen established related results for primitive rational-abundancy crossings. Nielsen and Chen–Tang treat corresponding equations at an exact fixed rational abundancy. The literature scout checked these distinctions. No priority claim is made. [Cohen](https://doi.org/10.1017/S1446788700019819) · [Nielsen](https://mathdept.byu.edu/~pace/BestBound_web.pdf#page=5) · [Chen and Tang](https://doi.org/10.1017/S0004972713000488)
