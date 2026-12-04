# Descent at a semiprime deletion denominator

Let h be odd and deficient and suppose p<q are primes with p≥2^100 and k=pq|h. Write d(x)=2x−σ(x), I(x)=σ(x)/x, and f_k(h)=1/k+Σ_{t|h,t≤k}1/t. If f_k(h)>2 then h contains a deficient divisor L=pqU where U<p, gcd(U,pq)=1, d(U)=3, and d(L)=2. Moreover U is square, 3∤U, and p≡q≡2 mod3. Since the least prime of U is at least 5, the gap between divisor sums 1 and this least prime is ≥4>d(U). Thus h cannot be divisibility-minimal among counterexamples to the assertion that the largest gap Δ(h) equals d(h). This closes every semiprime denominator with sufficiently large smaller prime at such a minimal input, with no upper bound on q or on any other prime or exponent. The assertion is a descent for deficient divisor sets. Its relevance and the exact preceding results for prime powers and nearby prime factors are given [in the full gap bridge](prime-power-reciprocal-gap.md).

Use L=lcm{t|h:t≤k}. Then f_k(L)=f_k(h), L is deficient, and every prime power in its factorization is at most k. As q²>k, write L=p^a qU where (U,pq)=1 and a≥1.

The estimates below use only the following explicit elementary prime product. For p≥2^100,

    (3/2) ∏_{p/4<l≤p or p²/4<l≤p²} l/(l−1) < 1.93,

over primes l. Indeed θ(x)=Σ_{l≤x}log l<4x log2 follows by bounding θ(2n)−θ(n)≤log binom(2n,n)≤2n log2 on powers of two, then summing to the next dyadic endpoint. Thus the logarithm of either product over (x/4,x] is at most 16x/[(x−4)log₂(x/4)], by counting primes there and using log(l/(l−1))≤1/(l−1). The sum of these displayed bounds for x=p,p² is less than 1/4. The director supplied this explicit cutoff. The inequality (3/2)exp(1/4)<1.93 follows, for example, by summing the exponential series with a geometric bound on its tail.

## When q≥p²

First any deficient odd V with p|V obeys the quantitative margin f_p(V)≤2−2/p² for p≥2^100. Reduce to the lcm pJ at cutoff p. All bases of J are <p. If I(J)≤1.93, the estimate f_p(V)≤I(J)+2/p suffices. Suppose I(J)>1.93. If J>p it has a divisor t in (p,p²/4]. To see this, let B be its complete part on primes ≤p/4. When B>p, crossing p one such factor at a time proves the claim. If some r>p/4 occurs and B≥4, start with r and append factors from B until crossing p. These crossings never exceed p²/4. Otherwise J≤p or B≤3, in the latter case I(J)≤(3/2)∏_{p/4<r≤p}r/(r−1)<1.93. Such a t gives

    2−f_p(V) ≥ 2/(p+1)−2/p+4/p² > 2/p².

If J≤p then J≤p−2. At d(J)=1, deficiency of pJ gives 2J<p+1, hence 2J≤p−1. Consequently d(J)/J−2/p≥1/(pJ)>2/p². At d(J)≥2, use 2/J−2/p≥4/(pJ). This proves the margin. Since p|L/q and the q-row is truncated at p,

    f_k(L)≤I(L/q)+f_p(L/q)/q<2q/(q+1)+(2−2/p²)/q≤2.

Thus a strict failure requires q<p², and now a∈{1,2}.

## When p<q<p²

Put c=L/(pq). If f_k(L)>2, then I(L)>2−1/(pq). Two bounds are

    I(c)>2−4/p,             I(U)>2−2/p−2/q>2−4/p.

For the first, I(L)/I(c)≤(1+1/p)(1+1/q), so 2−I(c)<(2p+2q+3)/[(p+1)(q+1)]<4/p. For the second, use I(p^a)<p/(p−1) and the exact q factor 1+1/q.

To guarantee f_k(L)≤2 it suffices that kΣ_{v|L,v>k}1/v≥1, since I(L)<2. The divisors k times every nonunit divisor of c already contribute I(c)−1 to this normalized tail. An additional contribution of 4/p therefore suffices. If t|U with p<t≤p²/4, the new divisor qt contributes p/t≥4/p. If q<t≤pq/4 the new divisor pt contributes q/t≥4/p. Both constructions are disjoint from the k-multiples.

We show U≤p. Every U-prime r>q is ruled out: up to pq/4 it is handled by pt, and above pq/4 the elementary argument below applies at k<4r. A U-prime between p and p²/4 is also immediately ruled out. This leaves possible U-primes in the narrow interval (p²/4,q]. If one such r occurs, there must be a divisor b|U with 4<b≤p/4. Otherwise the complete ≤p/4 part is at most 3 (even 3² would be forbidden), and I(U)≤(3/2) times the two prime products above, contrary to I(U)>2−4/p. Now b and r are coprime and q<4r, so q<rb≤pq/4, giving the required extra divisor. Thus all U primes are ≤p, and a U>p of index >1.93 has a divisor in (p,p²/4] by the same crossing argument used on J. This proves U≤p; in fact U≤p−2 and U>p/4 because d(U)≥1.

If a=1, all rows U,pU,qU are fully below k and only the unit of the pq-row appears. Consequently

    f_k(L)−2=(d(U)−d(L))/L.

As d(U)<4U/p<4 and d(L) is positive even with σ(L) divisible by 4, the only positive outcome is d(U)=3,d(L)=2. The exact latter equation is 3pq−(2U−3)(p+q+1)=2. It forces 3∤U. Also d(U) odd forces U square, hence U≡1 mod3. Since p,q>3 this equation modulo 3 forces both ≡2 mod3. U>1 since U>p/4. It is already a proper deficient divisor with Δ(U)>d(U).

Suppose a=2. At q≤4p the part of the p²-row strictly above k has normalized reciprocal weight

    (q/p)[I(U)−Σ_{t|U,t≤q/p}1/t] ≥ I(U)−4/3 > 4/p.

This row is disjoint from the baseline qr-multiples (here r=p). At q>4p with U>q/p, the one term p²U supplies q/(pU)≥4/p. In the only remaining case U≤q/p, the whole p²-row is below k. Except for k-multiples all rows are then fully counted, and the identical exact identity gives f_k(L)−2=(d(c)−d(L))/L, c=pU. Also d(U)<U(2/p+2/q)<2: when q≤p²−p use U≤q/p and strictness; otherwise use U≤p−2 and q≥p²/2. Hence d(U)=1. Write d₀=d(pU)=p−(2U−1), which is positive even and <2p. We have d(p²U)=p d₀−σ(U)=(p+1)d₀−p. If f_k(L)>2, then

    (q+1)d(p²U)=2p²U+d(L)<2p²U+d₀<2p(pU+1).

Since q≥pU, this implies d(p²U)<2p, giving d₀<3 and hence d₀=2. But d(L) is positive even because q has exponent one, contradicting d(L)<d₀. This completes all cases.

## Elementary near-prime cutoff used in the descent

In the preceding U-prime argument let k/4<r≤k, r>q, and write L=rV. Since r²>k the r-row exponent is one. If 3r≤k<4r, the r-row contributes ≤4/(3r), and the extra 1/k≤1/(3r). Deficiency gives I(V)<2r/(r+1). Hence f_k(L)<2r/(r+1)+5/(3r)≤2 for r≥5. If r<k<3r then only r is in this row. When k≥r+4, use 1/r+1/k≤2/(r+1). When k=r+2 the overrun is 2/[r(r+1)k]. As k|V, either V=k, in which case I(V)=(1+1/p)(1+1/q) is too small, or V>k. In the latter case cross k by multiplying one V-prime at a time: some divisor lies in (k,k²], removing at least 1/k²>2/[r(r+1)k] from the bound I(V). This is the director’s elementary replacement for the wider computer-verified collar.

## An absolute finite residual for semiprime denominators

For every odd prime p and all odd deficient V divisible by p,
f_p(V)≤2−2/[p²(p+1)]. In the one-prime proof of the preceding note, where the lcm is pJ, if J≤p the denominator pJ≤p² and the strict inequality gives a gap ≥1/p². If J>p and some divisor lies in (p,p²/2], combine the strict deficiency bound I(J)<2p/(p+1) with its missing reciprocal ≥2/p². In the remaining all-large-prime case the displayed product there gives a margin ≥4/(p+1)−2/p. These cover every odd p.

For q≥p²(p+1), using I(L/q)<2q/(q+1) together with this f_p bound in the q-row shows f_(pq)(L)<2, as 2/(q+1)<2/[p²(p+1)]. Thus any semiprime denominator at a divisibility-minimal counterexample satisfies p<2^100 and q<p²(p+1). In particular pq<2^400. For each remaining k, L is among the divisors of lcm(1,3,...,k), giving a finite decision procedure even with unbounded h. These cutoffs do not assert that this finite computation has been performed.

The mathematical descent, finite-residual inference and exceptional-row arguments are Team Nonexistence’s. The director supplied the explicit prime-band constant and the near-prime shortcut. The wider computational collar is independent. This leaves other types of deletion denominators and the small semiprime residual open. Director and referee review are pending.

## Complete descent for all p and q

The numerical cutoff p≥2^100 above can be removed altogether. For every odd deficient h and distinct primes p<q with pq|h, either f_(pq)(h)≤2 or a proper divisor U|h has d(U)=3 with Δ(U)>3. Consequently a divisibility-minimal odd deficient input with Δ(h)>d(h) must have an exceptional denominator with at least three prime factors counted with multiplicity and at least two distinct primes. This leaves the general deficient-gap identity and the original odd weird-number question open.

For every p≥53 use the variable comparison 2−4/p wherever 1.93 was used. In particular, if I(J)≤2−4/p then f_p(V)≤I(J)+2/p≤2−2/p². In the high-index crossing argument the small part consisting of bases ≤p/4 is either 1 or exactly 3, of index at most 4/3. In the absence of a divisor in (p,p²/4] there can be at most one occurrence of any primes from (p/4,p/2], since the product of two, including equal ones, lies in that forbidden interval when p>16. If one such prime m occurs, its exponent is one and all other remaining medium primes between p/4 and p must exceed p²/(4m). The prime p itself is absent from J and U. Thus an upper bound for I(J), or I(U) in the second crossing argument, consists of 4/3, the medium factor just bounded, and the saturated product on all primes in (p²/4,p²]. The latter can be included even in the one-band case where it is unnecessary.

The [independent verifier](semiprime-small-band.py) uses a prime sieve and integer upper roundings of each 1/(r−1) to bound band logarithms. For every 53≤p<293 the full product is strictly below 2−4/p. Among these primes the closest certified ratio is at 59, still below 0.996778. The source dependency for larger p is the pair of product bounds in Rosser and Schoenfeld, Theorem 8, (3.28)–(3.29), printed page 70. They bracket the product up to x by exp(γ)log x times 1±1/(2log²x), with the upper bound for x≥286 and the lower bound for x>1. These exact references were verified by the literature scout. For p≥293≥2^8 and log 2>2/3, use the coarse medium multiplier (1+4/p) times the product on (p/2,p]. The two band multipliers from the theorem are at most

    (8/7)(1+9/512)/(1−9/392),       (8/7)(1+9/2048)/(1−9/1568).

Both log-endpoint ratios are at most 8/7. Multiplication by (4/3)(1+4/293) gives 5198802147/2799190736<1.858<2−4/293. This proves all thresholds needed above. [Rosser–Schoenfeld primary source](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=7).

For 3≤p≤47 the exact pure-prime maxima f_p(V) over all deficient odd V divisible by p already give 2−f_p(V)≥2/(q+1) for all q>p except (11,13) and (17,19). These are finite generating-lcm computations over divisors of lcm(1,3,...,p), imposing divisibility by p and a strict integer deficiency test. The comparison at q≥79 is implied by that single endpoint. At the two residuals require also I(V₀)(1+1/q)<2 on the p-cutoff generating lcm V₀. This follows because V₀q divides the deficient h. The respective maxima fall to 1226/693 at V₀=693 and 1399/765 at V₀=765, with margins 160/693>1/7 and 131/765>1/10. The q-row estimate f_(pq)(L)≤I(L/q)+f_p(L/q)/q<2q/(q+1)+(2−2/(q+1))/q=2 closes every small pair. The single verifier recomputes every small maximum with exact rational arithmetic. [Receipt](semiprime-small-band.txt).

Team Nonexistence supplied the refined scarce-medium-prime bound, the saturated 4/3 small-component value, the two conditional small-prime maxima, and the full all-pair conclusion. The director gave the unconditional large-p cutoff and removal of the computer collar. Computational and literature-dependent parts of the sharper cutoff remain available separately for the director and referee.
