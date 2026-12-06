# Two nearby primes bridge predecessor sum holes

## Additive lemma

Let K>1, let s=σ(K)−K and δ=K−s>0. Suppose S*(K) contains [g,s−g] and its maximum adjacent gap is at most 2. Let p<q<2p be distinct primes coprime to K. Assume

    K≥3δ+6g,       q≤s−2g+1.                              (1)

Then the proper-divisor sums of N=Kpq contain the whole integer interval

    [g, σ(K)(p+1)−g(p+1)].                                (2)

This is an unconditional additive statement about the indicated K,p,q, independent of whether N is abundant.

Proof. Write W=s−2g+1. Since p<q≤W, each translate of [g,s−g] by an integer multiple of p has W consecutive integers, and translates separated by p meet or touch. For each t∈S*(K), both [pt+g,pt+s−g] and its translate by q are sums of proper divisors of N: the first uses unscaled and p-scaled proper K-divisors, and the second additionally uses the single divisor q. All these rows are disjoint. When adjacent t-values differ by 2, the q-translated first interval bridges to the second: the two differences in starting points are q and 2p−q, both at most W. If they differ by 1, the two intervals already join. Since 0,s∈S*(K), these intervals cover at least

    [g, (p+1)s−g].                                        (3)

Next take only coefficients t∈[g,s−g] in the p-row. Their consecutive translates cover the long interval

    C=[(p+1)g,(p+1)(s−g)].

Every divisor of Kp is proper in N. Complementing subsets among all divisors of Kp yields the additional interval

    C'=[(p+1)(K+g),(p+1)(K+s−g)].

Let t0=δ+2g. Condition (1) ensures t0∈[g,s−g]⊂S*(K). Add a disjoint q-scaled representation of t0 to C. Its starting shift qt0 is at least (p+1)(δ+2g), because q≥p+1. Also q<2p and K≥3δ+6g give

    qt0 < 2p(δ+2g) ≤ (p+1)(s−2g).

The shifted C therefore joins both C and C'. (The first inequality reaches C'; the second keeps its beginning at or before C's end, allowing adjacency.) Thus all of [g(p+1), σ(K)(p+1)−g(p+1)] is covered. This joins (3), since s≥2g and p≥1, proving (2).

## Conditional abundance corollary for any deficit

Assume further that N is abundant, so E=σ(N)−2N>0, and set

    T=σ(K)(p+1),     D=δp−σ(K),     E=T−Dq.

If E≥g and Dq≥g(p+1), then (2) represents E and N is semiperfect. These extra inequalities are explicit; no assertion is made that every two-prime first crossing satisfies them.

## The stated δ=6 range

Suppose δ=6, K is odd with 3 exactly once and 5|K, p,q are fresh primes with K/2≤p<q, N=Kpq is abundant, and K has the stipulated center and gap conditions with g≤26. If K≥6g+18 and

    q≤K−5−2g,                                              (4)

then N is semiperfect.

Indeed T=(2K−6)(p+1), D=6p−2K+6≥K+6. Since D>0 and E>0,

    p<q< (2K−6)(p+1)/(6p−2K+6) < K.                       (5)

The last inequality follows because this rational bound decreases in p and at p=K/2 is (K−3)(K+2)/(K+6)<K. Thus q<2p, and (4) supplies the second hypothesis of (1); K≥6g+18 is the first. Moreover Dq≥g(p+1), because q>p, D≥K+6 and K≥g. The lemma handles E≥g.

For E<g≤26, both T and D are divisible by 6 because 3|K, so E is one of 6,12,18,24. Since K≥6g+18>15, the proper divisors 1,3,5,15 represent 6,18,24. The gap hypothesis forces 7|K or 11|K: otherwise 3 occurs only once, and the only divisors of K below 13 are 1,3,5; their subset sums end at 9, and the next possible sum is at least 13, contradicting maximum gap 2. Then 12=5+7 or 12=1+11. In all cases E is represented by proper divisors of N.

The explicit uncovered q-strip is

    K−5−2g < q < (2K−6)(p+1)/(6p−2K+6),                 (6)

in addition to the original primality and first-crossing requirements. The present lemma does not claim that the strip actually contains a permissible prime. The director has independently reported a stronger all-height exclusion of this particular late δ=6 sole-3 branch; the interval result is recorded as an independent sufficient construction, not as a needed premise of that exclusion.

## Scope for larger prime clusters

A represented abundant Kpq immediately makes every multiple semiperfect. More generally, in a long tied-prime cluster one can apply the additive lemma to the first two selected fresh primes if a center and gap-2 certificate already exists at the deficient base, and use the corollary if that two-prime product is abundant. If abundance occurs only after more primes, the lemma does not automatically propagate the required center and gap-2 hypotheses to a larger deficient prefix. Establishing such propagation, or finding a direct multirow overlap, remains open here; no seven-prime conclusion is asserted.

## A tied-prime block that tolerates primes larger than the base

A second, independent construction does not require p≤s−2g+1 or gap-2 fringe control. Let S*(K) contain [g,s−g], and set h=s−g, W=s−2g+1. Let p<q be fresh primes and d=q−p≤W. Set

    R=max(0, ceil((p+d−W)/d)).

If R≤h−g, then proper-divisor sums of Kpq cover the interval

    [p(2g+R)+dg+g,
     p(2h−R)+dh+h].                                         (7)

Proof. Pick x,y∈[g,h] as separate proper-divisor subset sums in the p- and q-scaled K rows, and z∈[g,h] in the unscaled row. For any integer m=x+y in [2g+R,2h−R], the admissible y values run consecutively from max(g,m−h) to min(h,m−g), and their difference is at least R. For this m the sums are pm+dy+z; since d≤W, varying y joins the W-long z intervals. The resulting interval has at least W+dR≥p+d consecutive integers. When m increases by one, the lower endpoint increases by p or p+d, so consecutive m intervals join. At the first m the least y is g, and at the last m the greatest y is h, giving (7). All three scaled rows are disjoint because p,q are fresh.

For a cluster of further distinct fresh primes r_i, every divisor r_i is in a row disjoint from those used above. If r_i is at most the current interval length, adjoining that coin joins a translate and extends the upper endpoint by r_i; this can be iterated over any number of additional cluster primes. This creates a certified long interval even when the first two primes exceed K. However, neither (7) nor the extension proves that the actual first-abundance excess lands in the interval, so this is a construction for the seven-or-more-prime problem rather than a resolution.
