# Reciprocal-tail cap from a centered seed

Let M be odd deficient, let g=gcd(2M,sigma(M)) (possibly even), and suppose its ordinary proper-divisor subset sums have isolated holes and contain [F,s(M)-F], with every positive multiple of g below F represented. Set rho=(s(M)-2F+1)/M>=2/3 and kappa=g rho/2. Suppose an increasing fresh odd prime sequence satisfies, for each suffix beginning at p_i, sum_{j>=i}1/p_j<=kappa/p_i. Exponents are unrestricted.

At a deficient prefix X, g divides D_X>0. If the remaining tail can become abundant, saturation and the union bound give
D_X/(2X)<sum_{j>=i}1/p_j<=kappa/p_i,
so p_i<2kappa X/D_X<=rho X. Since s(X)/X is nondecreasing and (2F-1)/X decreases, rho X is at most the current center width s(X)-2F+1. The audited isolated-hole center invariant therefore passes each fresh block, with the same F. The first nondeficient crossing is perfect or has positive excess divisible by g. Such an excess is either below F and represented by hypothesis, or in the retained center (the upper endpoint follows from s(N)-E=N>F). Thus the crossing and all later extensions are semiperfect. This uses g-divisibility only, not a complete g-lattice.

For M=906465 and F=92, the certified values give rho=786792/906465 and kappa=786792/8633=91.1377273.... Therefore any tail of at most 91 distinct fresh bases qualifies. Any finite tail with consecutive ratios at least kappa/(kappa-1)=1.01109413... also qualifies, at arbitrary rank and exponents, by a geometric-series bound. Earlier 906465 analyses obtain stronger counts in more specialized recovered-pair geometries; this direct cap criterion should not be described as replacing those. It does not bound tails that fail the reciprocal condition.

## Sharpened cap

The constant can be increased to kappa*=g(M-g-2F+1)/(2M). Write C=2F-1. At every deficient prefix, retained width W_X=X-D_X-C>=2X/3 gives D_X+C<=X/3. The function D*(1-(D+C)/X) is increasing on this interval, so for D_X>=g,
D_X W_X/(2X) >= (g/2)(1-(g+C)/X) >= (g/2)(1-(g+C)/M)=kappa*.
Thus the same saturation proof gives p_i<W_X whenever every reciprocal suffix is bounded by kappa*/p_i. For 906465, kappa*=906072/8633=104.9544770..., so every tail of at most 104 distinct fresh bases qualifies; the corresponding geometric ratio is approximately 1.0096195953. This improves the previous simple direct cap, while leaving tails outside that reciprocal condition and specialized stronger recovered-pair results separate.

## Up to 107 fresh bases for the 906465 seed

Assume the independently established all-exponent exclusion of exact normalized deficiency 1 for 906465U when U has at most two fresh prime bases; see `../hundredtwentyninth/duet17-review.md`. Suppose a completion has at most 107 distinct fresh bases and is abundant but not semiperfect. If no cap fold fails before its first nondeficient crossing, the invariant and 210-divisible low-excess argument above make that crossing semiperfect. Thus a first failure exists. It must be at a deficient prefix X: an earlier perfect crossing, or an abundant crossing with retained radius 92 and positive excess a multiple of 210, would already make the full number semiperfect.

At the first failure p>W_X, at least 105 distinct bases remain, because any suffix with at most 104 bases satisfies the kappa*=104.954... reciprocal bound. Hence at most two fresh bases were consumed before X. Since W_X>=2X/3, saturation implies D_X/(2X)<sum 1/p_i<=t/p, so D_X<3t<=321. The positive deficiency is divisible by 210, so D_X=210. This is exactly the excluded normalized-d=1 precursor of rank at most 2. Rank zero is included: U=1 gives normalized deficiency 569, not 1. Therefore every abundant completion of 906465 by at most 107 fresh distinct bases, at arbitrary exponents and sizes, is semiperfect, conditional on the cited precursor proof and seed certificates. This is a seed-specific conclusion and does not claim an unrestricted odd-weird solution.
