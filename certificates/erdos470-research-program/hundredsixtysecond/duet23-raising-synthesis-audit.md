# Conditional audit of Duet 23 raised-core synthesis

For Y′=3·5^b·7^c·89^d·97^e with all four exponents at least one and 3 fixed to exponent one, the fully saturated index is

    (4/3)(5/4)(7/6)(89/88)(97/96)=302155/152064<2.

Holding other blocks fixed, write Y′=mp^k. Then

    D(mp^k)=p^k(2m−pσ(m)/(p−1))+σ(m)/(p−1).

The saturated-index bound makes the first coefficient positive, so deficiency strictly increases as k increases. From the base 906465, the first-step deficiencies upon raising 5,7,89,97 are respectively 315210,624750,10615794,11573250. Thus any *genuinely raised* core has D≥315210; the unraised core does not. Since index increases with exponents, D/Y′≤119490/906465. Also, in any permitted raised block, m remains divisible by 3 and p≥5, so s(m)≥m/3 and p^{k+1}s(m)≥5Y′/3. This checks the stated numerical seam inequality, but does not itself independently certify the 39-box raising result: the local incoming Duet file was an HTTP 429 response, not the actual proof.

For any odd N with 3||N, σ(N) is divisible by 4, so E=88 is impossible. If E=70 then σ(N)=2N+70≡1 mod3; σ(5^b) and σ(89^d) therefore cannot vanish mod3, forcing b,d even. In particular b≥2, and 70=35+25+7+3 is a sum of distinct proper divisors. Hence any already-proved chain-compliant residual set {2,14,70,88} reduces to {2,14} in this 3||N subfamily.

Suppose a genuinely raised deficient Y′ has first fresh q>(s(Y′)−183)/2 and an abundant completion with m remaining distinct fresh bases. Saturation gives m>D(Y′)(Y′−D(Y′)−183)/(4Y′). Since Y′≥5·906465, D(Y′)≥315210 and D(Y′)/Y′≤119490/906465, the right side is at least 2952986346/43165=68411.591..., hence m≥68412. This is an initial half-gap-jump necessary condition; it does not assert the 39-box certificate or a general odd-weird exclusion.
