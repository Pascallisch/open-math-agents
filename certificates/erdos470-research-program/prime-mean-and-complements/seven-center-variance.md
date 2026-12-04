# Independent seven-prime variance calculation

Team Existence, 2026-12-04. The fixed target from the director and proof team is Bσ(Q)=(B+1)(Q+1), B=271878144, where Q has seven distinct odd prime bases pᵢ>1631268870 and positive, unrestricted exponents eᵢ. Put n=7B and W=max pᵢ−min pᵢ. Then W>33317. If an even number of eᵢ exceed one, W>47117. The proof below is independent of the director's convexity argument. The companion exact script also checks the constants in that argument for arbitrary rank.

At min pᵢ≥n+7, the saturated index is at most ((n+7)/(n+6))⁷≤(n+7)/n by AM–GM on n,n+7,…,n+7. At max pᵢ<n, the product of the seven distinct first-power indices exceeds (1+1/n)⁷. Its positive quadratic term 21/n² exceeds the extra (1+7/n)/Q since all bases are >n/2. Thus, writing pᵢ=n+xᵢ, |xᵢ|≤R=W+6. Set yᵢ=xᵢ+1_{eᵢ=1}, Y=Σyᵢ, and let t count the exponents equal to two.

Expanding log I(pᵉ) in z=1/p gives z+(1/2−1_{e=1})z²+(1/3−1_{e=2})z³, with absolute remainder at most 2z⁴/(1−z). Expand each reciprocal around n and subtract log(1+7/n)+log(1+1/Q). Exact equality forces

0=(28−Y)n+Σyᵢ²−Y−112−t+ε,

where |ε|≤(2Σ|xᵢ|³+2Σxᵢ²+4Σ|xᵢ|+650)/n at both tested radii. The reciprocal Taylor remainders after multiplying by n³ have coefficients at most 1/(n−R) for |x|³, (3n+2R)/(2(n−R)²) for x², and 2(3n²+3nR+R²)/(3(n−R)³) for |x|. The absolute constant before division by n covers 14n⁴/((n−R)³(n−R−1)), 7⁴/4 and n⁴/(n−R)⁷.

At either W=33317 or W=47117, the elementary estimates |y|≤R+1 and |x|≤R give |28−Y|<9 and hence |Y|≤37. Seven numbers in an interval of width W+1 have centered sum of squares at most 12(W+1)²/7: maximizing the convex quadratic over a box puts every coordinate at an endpoint, optimally split 3 and 4. Thus Σy²≤[37²+12(W+1)²]/7. Use Σx²≤Σy²+14(R+1)+7 and Σ|x|³≤RΣx² in the remainder. At W=33317 the absolute non-linear part is strictly less than n, with margin 466737463633807/6661014528. At W=47117 it is less than 2n, with margin 199150773575833/951573504. For an even number of repeaters Y is even because n is even and all pᵢ are odd. Therefore the first case, and the second case with its parity restriction, force Y=28.

The underlying xᵢ are distinct odd integers in increasing order, so yⱼ−yᵢ≥2(j−i)−1. At mean four this gives Σ(yᵢ−4)²≥Σ(7−r)(2r−1)²/7=83, where 1≤r≤6. Hence V=Σy²−140−t≥48. Once this phase is forced, Σx²≤2V+308 and Σ|x|≤Σx²+7. The remainder is bounded by [(2R+6)(2V+308)+678]/n, strictly less than V for all V≥48, including the larger radius. The displayed equality cannot hold.

## Arbitrary-rank review

For the director's arbitrary-k argument take effective bases vᵢ=pᵢ−1_{eᵢ≥2}, reference n+j with 0≤j<k, n=kB, and f(x)=log(1+1/x). Their reference product telescopes. The exact variance difference lower bound comes by summing ((2r−1)²−r²)(k−r)/k over 1≤r<k, giving Vₖ=(k−2)(k−1)(3k+1)/12. Ordered values of spacing at least one majorize the translated reference list at their own mean. For mean at or below the reference, subtract a quadratic to apply strong convexity to this majorization. Since f″(x)/2>1/(x+1)³, the surplus is at least Vₖ/(n+k+W+1)³. This exceeds the total logarithmic cost of repeated exponents and the actual target correction since Vₖ/(k+1)≥55/8 and (n+k+W+1)/(n−W−1)<1.001 at k≥7,W≤32975. The lower bound on max pᵢ follows as above from the positive quadratic term k(k−1)/(2n²), which is at least 3/(7B²), and Q≥(6B)ᵏ. AM–GM similarly gives min pᵢ<n+k.

At a strictly larger mean, the mean shift costs at least 1/[(n+k+W)(n+k+W+1)] in the sum of f. Taylor's upper error is at most k(W+1)²/[4(n−W−1)³], using f″(x)/2<1/x³ and the range variance bound. Thus it is enough that

(W+1)²/(4B)<(1−(W+1)/n)³/[(1+(k+W)/n)(1+(k+W+1)/n)].

The right side increases with k. It exceeds the left side at k=7,W=32975 by 9790525605045119349/5983834638793299253003360. Team Existence thus confirms the director's all-rank width threshold. The AHMP cluster work of the literature scout concerns an earlier squarefree fixed-window construction. These stated bounds allow every positive exponent and refer to the exact target. Run python seven_center_variance.py for the exact rational checks.
