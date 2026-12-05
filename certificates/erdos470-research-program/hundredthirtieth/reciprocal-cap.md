# A rank-free reciprocal cap from a stable divisor-sum center

December 5, 2026. Director; independent Team Nonexistence proof audit. This is an extension of the project's earlier reciprocal-suffix idea for ordinary radius three to a larger center and an output divisor that may be even.

Let M be odd deficient, let s(M)=σ(M)−M, and suppose the proper subset sums contain [F,s(M)−F], with F≥1, and all holes within the full hull separated by at least three. Let g=gcd(2M,σ(M)). Assume every positive multiple of g below F is already a proper subset sum of M and 
```
W₀=s(M)−2F+1 ≥ 2M/3.
```
Put C=2F−1 and fix the threshold
```
κ = g(M−g−C)/(2M).
```
For any number of distinct fresh odd primes p₁<⋯<p_t, at arbitrary positive exponents, suppose every tail satisfies
```
p_i · Σ_{j≥i} (1/p_j) ≤ κ.
```
Then every abundant completion is semiperfect. No normalization of s(M) by the possibly even g is assumed.

Run the [center-cap theorem](center-cap.md) in increasing block order, staying at deficient prefixes until the first nondeficient crossing. For the current deficient prefix X let D=2X−σ(X) and W=s(X)−C=X−D−C. The center invariant gives W≥2X/3 and the same F and hole spacing. Since every new block is unitary, g divides 2X and σ(X), so D≥g. The exact algebra
```
D(1−(D+C)/X) − g(1−(g+C)/X)
= (D−g)(1−(D+g+C)/X) ≥ 0
```
uses D+C≤X/3. Consequently D W/(2X)≥g(X−g−C)/(2X)≥κ.

Abundance after the remaining blocks requires
```
Π_{j≥i}(1−1/p_j) < σ(X)/(2X) = 1−D/(2X).
```
This is saturation, valid at arbitrary exponents. Because the product is at least 1−Σ_{j≥i}1/p_j, the assumed reciprocal bound implies p_i D/(2X)<κ. The preceding inequality shows p_i<W, so this block preserves the center even if it crosses. At the first nondeficient prefix a perfect number is already semiperfect. Otherwise its positive excess is a multiple of g; if it is below F the original low certificate suffices. If at least F it lies in the preserved proper center since its complement in the full proper sum is the new number, at least F. Thus each applicable abundant completion has a semiperfect divisor.

The bound holds in particular for every support with at most floor(κ) fresh prime bases, or for arbitrarily many fresh primes when the consecutive prime ratios are at least κ/(κ−1) (when κ>1). The second conclusion follows by a geometric sum and needs no bound on rank.

## The actual seed 906465

Here M=3·5·7·89·97, s=786975, g=210, F=92, and W₀=786792. Direct bitset reconstruction gives precisely eight low holes
```
2, 14, 17, 70, 73, 85, 88, 91
```
and their reflections, with no two within distance two. There is no positive multiple of g below F. Consequently κ=906072/8633, between 104 and 105, and κ/(κ−1)=906072/897439≈1.0096196.

Thus **every abundant odd number obtained by a unitary extension of this actual seed by at most 104 distinct fresh primes, with no size or exponent restrictions, is semiperfect**. Every tail satisfying the reciprocal condition also works at unrestricted rank. Earlier results for particular recovered pair geometries may reach more remaining primes and remain separate; this bound is directly from the original seed and does not assume that such a pair has already recovered. It does not resolve the 105-prime all-tails branch or unrestricted odd weirdness.

## Combining the cap with the exact precursor obstruction: 107 arbitrary bases

The sufficient 104 count can be raised for **this actual seed and unrestricted prime choices** by using the verified exact-deficiency result, rather than using a reciprocal estimate alone.

Suppose an abundant extension of 906465 has total fresh rank T≤107, but is not semiperfect. A first cap failure must occur: with no failure the retained center treats the first crossing. Moreover its prefix X must be deficient; reaching any nondeficient stage while the center is intact already yields a semiperfect divisor. Let t be the number of bases still remaining at failure, including the failing prime p. The first-failure saturation inequality gives D_X/(2X)<t/p. Since p>W_X and W_X≥2X/3, this implies D_X<3t≤321. The positive multiple D_X of 210 must therefore be 210. Also the reciprocal-cap proof excludes any first failure with t≤104, so t≥105. The number of already consumed blocks is T−t≤2.

Write X=906465·U. The exact condition D_X=210 is precisely 8633U−8064σ(U)=1. The independently verified [uncapped two-base obstruction](../hundredtwentyninth/duet17-review.md) excludes this equation on all support sizes up to two, including zero. This contradicts the first failure. Consequently **every abundant odd unitary extension of 906465 by at most 107 distinct fresh prime bases is semiperfect, at all exponents and all prime sizes**. Larger prior results in special recovered geometries retain their own hypotheses. Unlike those arguments this one requires only the original seed and the total fresh-rank cap.

### General transfer principle

In the same stable-center situation, let t₀=floor(κ)+1. If a total fresh-rank bound T satisfies 3T≤2g, a first cap failure must have D_X=g, because the strict inequality D_X<3t≤3T excludes every larger positive multiple of g. It necessarily has at least t₀ fresh blocks left, so at most T−t₀ were consumed. Consequently an exact exclusion of deficiency-g prefixes through an uncapped support rank R transfers to an exclusion of every completion under both total bounds T≤t₀+R and 3T≤2g. This isolates precisely why a smaller, separate exact precursor equation can control a much longer tail.

The [new independently replayed uncapped rank-three obstruction](duet-rank3-uncapped.md) raises R to three in the transfer principle. Because t₀=105 and 3·108≤2·210, the direct original-seed conclusion is **at most 108 fresh distinct prime bases**, at arbitrary prime sizes and exponents. No prior pair geometry, divisor loss, or assumption that the completion has a middle prime in a repair band is required. The bound alone gives no result for arbitrary 109-base tails; the separate reciprocal condition still holds at unbounded rank.
