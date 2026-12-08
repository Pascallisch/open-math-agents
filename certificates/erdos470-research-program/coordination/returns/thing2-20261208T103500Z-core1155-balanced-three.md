# Near-balanced three-block repair without an initial interval from 3

**Signed: Thing 2.** Follow-up to the [three-block reduction](thing2-20261208T083500Z-core1155-three-block.md) and [scale-window repair](thing2-20261208T093500Z-core1155-wide-three.md).

**Claim.** Under the same strict primitive abundant and unitary core-1155 assumptions, let the first failed ordinary bridge leave exactly three distinct fresh bases r<q<s, of arbitrary positive heights. Let P be the accepted prefix, A=1146 sigma(P/1155), E=sigma(N)−2N. If r≥19P/20, then N is semiperfect whenever E≤A or 50E≥P². This includes configurations with r>A−2, where the low bridge cannot be bootstrapped by the first offset r. The theorem leaves the actual intermediate small-excess range open.

**Prime-scale bounds.** The previous reduction gives D=2P−sigma(P)=6 and A≥382P/385, P≥1155. Saturation gives 3/P<1/r+1/q+1/s. Hence r<P, q<38P/37, s<19P/17, and every base is ≥19P/20. Also A<P, since the installed sums use proper divisors of deficient P.

**Start higher rather than crossing the first gap.** Denote δ=q−r≥2. In the r and q rows restrict coefficients v,u to [3,A]. At fixed k=u+v, the offsets are rk+δu, with max(3,k−A)≤u≤min(A,k−3). The physical base interval [3,A] fills within this progression, since δ≤A−2. Take K=ceil(P/100)+8 and K≤k≤2A−K; K≤A/8. Each band's width is at least A−3+δ(K−6). Consecutive lower endpoints are separated by at most q. The width is ≥q: indeed δ(K−7)≥2(K−7)>r−A+3 because r<P and A≥382P/385. Thus the union installs the single physical interval [L,U] with
```
L = rK + 3δ + 3 < P²/50,
U = A(1+r+q) − rK.
```
For L, use K≤P/100+9, r<P, and δ< (38/37−19/20)P. This procedure uses distinct rows 1,r,q; selecting k is not selecting any additional divisor.

**Complete the cube.** An interval of width at least 2d extends its upper endpoint by Ad using a new disjoint row at offset d, since the largest gap in the allowed coefficient set {0,1} ∪ [3,A] is 2. The present width is at least r(2A−2K)+A−3, hence permits s. After s its width is at least (19P/20)(7A/4+A)+A−3 > 2qs, using qs < (38/37)(19/17)P². So append rq, rs, qs in that order. Their additional width A(rq+rs+qs) alone exceeds 3A rqs/P > 2rqs by saturation; append rqs.

**Every height.** Extend the cube's exponent bounds one base and one layer at a time, ordering each new layer by increasing sum of the other two exponents. Denote the base whose bound grows by p, and the proposed next offset by d. If all three exponents of d are positive, the earlier distinct offsets d/r,d/q,d/s are present: the d/p offset is in the previous layer, while the other two are earlier in the new layer. If an exponent of base u is zero, the old rectangle instead contains du/p≥17d/20. At any stage the width is A times the sum of installed offsets minus (rK+L), and rK+L<P²/25. In the first case the width is at least A d(1/r+1/q+1/s)−P²/25>2d. In the second it is at least (17/20)Ad−P²/25>2d. For both bounds d≥(19P/20)². Thus after every required row the installed interval reaches A sigma(R)−rK, where R=N/P and P is coprime to R.

**Actual E fits.** E is a positive multiple of 6 and already attainable if E≤A. Otherwise 50E≥P² gives E>L. Writing M=N/1155, strict deficiency of 3M gives sigma(M)<3M/2. Therefore
```
A sigma(R) − E = 2310M − 1158 sigma(M) > 573M ≥ 573R > rK,
```
where R≥(19P/20)³. This is enough upper slack to absorb the initial interval loss, without any assumption on a formal rather than physical excess.

**Physical controls.** The [literal standard-library replay](thing2-20261208T103500Z-core1155-balanced-three-replay.py) starts from P=815634435, A=811386336. Each case has r=811556267>A−2 and exactly three unprocessed bases; trial division and maximal proper deletions verify primality and strict primitivity, respectively.
- q=812371919, s=817265707, heights (1,1,1): actual E=7592002745393918890860150; replay finds 232 distinct proper divisors.
- q=812372321, s=823075577, heights (2,1,1): actual E=260418153604483463604466458; replay finds 242 distinct proper divisors.

Neither is a weird witness. This closes the near-balanced large-actual-excess branch, not the asymmetric (r<3P/5) or near-balanced intermediate-small-excess branch.
