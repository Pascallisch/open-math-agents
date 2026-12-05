# Dense-divisor exchange at a first cut

Suppose d|N is a proper cut divisor, and the exchange-mass budget from first-cut-target-repair.md is at most δ=(D(d)+2A−2−R)/d, where R≥0 is the reserved seed mass at least d. Let q|N/d be prime and set d_(q)=d/q^{v_q(d)}. If q<d_(q), take the least divisor u of d_(q) exceeding q. If adjacent divisors of d_(q) have ratios at most t_q, then u≤t_q q, and gcd(u,q)=1. The exchange (u,q) contributes q/u≥1/t_q. Hence δ<1/t_q rules out q<d_(q). The strict inequality is essential for this direct argument. For a fresh prime q∤d, the same proof uses divisors of d and shows q>d when δ is below the reciprocal of their maximum ratio.

For d=43785, D(d)=210. With A≤92, δ≤56/6255<1/5. The complete q-part deletions for q=3,5,7,139 have maximum consecutive-divisor ratios 5, 3, 139/45, 3, and each q is strictly below its corresponding d_(q). Thus a surviving cut is unitary; the maximum ratio for d itself is 3, so every fresh prime q>d. If an abundant N=dB has m such bases, saturation and ∏(1−1/q)≥1−Σ1/q imply Σ1/q>D(d)/(2d)=105/d, while each 1/q<1/d; hence m>105. No divisor involving B lies below d, so the tracked-interval inequality gives E≥s(d)−A+1+R≥43484+R, provided the cut is still beyond the actual target interval.

For d=1155, D=6 and A≤3 gives δ≤2/231<1/5. The deletion ratios for q=3,5,7,11 are 5,3,3,3, each q<d_(q), and the full-d ratio is 3. Therefore the same argument gives a unitary tail with every base >1155, m≥4, and E≥1147+R. These are conditional constraints at a genuinely failed cut, not constructions or unrestricted exclusions.

## Parity-aligned core splice

Suppose an odd deficient core d=hL has D(d)=2h>0, 8|σ(d), and proper-divisor sums contain [F,d−2h−F] with F≤h. Then h and L are odd, and 8|2h(L−1) implies L≡1 mod4. In any odd unitary completion N=dB, both σ(d) and 2dB are divisible by 2h, and in fact σ(d)≡0 mod4h and 2dB≡2h mod4h. Therefore E≡2h mod4h.

The old full-divisor sums contain [F,d−2h−F] and [d+F,2d−2h−F]. The intervening missing interval is centered on d−h≡0 mod4h and has integer radius h+F−1<2h; the class 2h mod4h misses it. The outer fringes contain no positive member of this class because F≤h and σ(d)=2d−2h is a multiple of 4h. Consequently every positive E≤σ(d) is represented. A weird unitary completion must have E>σ(d), and its congruence then implies E≥σ(d)+2h=2d.

Independent subset-sum bitsets verify the necessary proper centers [92,43483] for d=43785, h=105, and [3,1146] for d=1155, h=3. At either failed cut, R≤D(d)+2A−2<d, so R=0: any reserved seed divisor at least d would contribute at least d by itself. The splice is conditional on an actual unitary completion and excludes only its low exact-excess range.

## Rough-unitary splice without the 8-divisibility hypothesis

Let d=hL be an odd deficient core with D(d)=2h, L>3, F≤h, and proper sums covering [F,d−2h−F]. For every odd unitary completion N=dB, σ(d)=2h(L−1) is divisible by 4h since L is odd, while 2dB≡2h mod4h. Therefore E≡2h mod4h regardless of 8|σ(d).

The central seam between the proper-core center and its d-translate has integer radius h+F−1<2h about d−h. If L≡1 mod4 that center is 0 mod4h and the seam contains no allowable excess. If L≡3 mod4 it contains only E=d−h. In that exceptional case the exact equation reduces to

    (L−1)σ(B)−LB=(L−1)/2.

Thus K=(L−1)/2 divides LB, hence B since gcd(K,L)=1. If all prime factors of B exceed d, this is impossible: L>3 gives 1<K<d. As before, the low and high outer fringes contain no allowable excess, so a weird rough unitary completion has E≥σ(d)+2h=2d.

For d=585, h=39, L=15, σ(d)=1092 and the proper center is [36,471]. At a failed cut with A≤36 the exchange budget is at most (78+72−2)/585=148/585<1/3. The full divisor sequence of 585 has maximum consecutive ratio 3, forcing every fresh tail prime above 585. An old residual q is impossible by the coprime exchanges (q,u)=(3,5),(5,9),(13,15), each u|585/q^{v_q(585)} and q/u>148/585. Thus the completion is unitary and rough, with more than D/2=39 distinct tail bases; the splice gives E≥1170. Moreover R=0 since D+2A−2≤148<585. This is conditional on the failed-cut hypotheses and exact weirdness, not a stand-alone exclusion.
