# Quantitative height synthesis: actual-input audit

7 December 2026. The director supplied the synthesis, the proposed effective bounded-rank gap, and the virtual-reference construction; this note checks the transfer and the proposed gap constant using Nonexistence I’s effective-gap event proof and the established convex-reset lemma. It makes no new Erdős 470 claim.

Take κ=B/A, h≥2, and assume every relevant actual partial index with at most h blocks is at most κ−η, η>0. The partial events and saturation limits must be taken only from genuine deficient-input support; in the exact Q application the auxiliary bound σ(315)/315=208/105 changes the threshold to κ=105/104. For primitive odd N, κ=2. In either application a partial product without saturated blocks is strictly below the threshold because it divides an appropriate deficient input. For a nonempty saturated set S, let P be its largest prime and let u contain all live full blocks, with gcd(P,u)=1. If P∤B, equality of the limiting index to B/A would imply

    Aσ(u) ∏_(q in S)q = B u ∏_(q in S)(q−1),

whose left side is divisible by P and right side is not. In the Q construction the premise P∤105 follows from its required gcd(Q,105)=1. The no-live case at κ=2 uses actual strict deficiency; it does not extend to arbitrary odd inputs.

For the effective gap apply the event proof in `nonexistence/nonexistence-i-20261207/105-104-effective-gap-terra.md`, with at most h blocks. Each selected block enters its saturated state at event q; a finite block exits at q^(b+1). At each stage, if no block is live the index is that of a proper divisor of the deficient input; if one is live the largest-live-prime argument above excludes equality. The product P of event sizes already passed bounds the rational denominator of the stage index, so its distance from B/A is ≥1/(AP). Each remaining event of size t changes the current index by at most (3/2)^(h+1)/t. With m=A·2^(h+3)(h+1), the first event t≥mP leaves total later movement ≤1/(2AP); before such an event, the update P→Pt<mP² yields P<m^(4^h−1) after at most 2h events. Consequently the final gap is ≥m^(−4^h); the proposed η with twice the base is weaker and valid. The all-events-before-cut case is even simpler. This adapts NI’s rational-gap proof to κ=2 using actual deficiency in place of its odd-numerator/even-denominator condition.

For the virtual construction cap each of the first h actual slope-ordered block bases at L=2+ceil(8κh/η). These capped bases may be composite or repeated and are not claimed to be physical primes. Separate the actual low-base factors from the at most h artificial factors at L. The former form an actual partial event, and the latter have product at most (L/(L−1))^h. Hence their combined index is at most (κ−η)(L/(L−1))^h≤κ−3η/4, using η/(8κ)≤1 and the exponential upper bound.

Set z=ceil((Ap(L+1)^h)^(1/2^h)). If p≥A(L+1)^h, then z^(2^(h−1))≥L+1. The cost inequality at h is Ap(L+1)^h≤z^(2^h); incrementing any positive virtual height maintains it because the right-side exponent grows by at least 2^(h−1). Beyond h use the usual reference bases z^(Dprev)−1. Their index product is at most 1+2/(z^(2^h)−3), using D_h≥2^h. The stated large-p threshold p≥16κ/η+8 makes this less than 1+η/(4κ). Thus the full virtual index stays strictly below κ. The convex tangent and Abel comparison, with actual prefixes and their prescribed actual slope order, forces a reset if the physical event reaches κ.

At such a reset the physical first-crossing argument and the convex suffix lemma must be applied with the correct physical multiplier and integer divisibility; the established reset step gives p^a<z^D. Under additionally p≥2^(2^h),

    log z/log p ≤ 3/2^h.

Indeed z≤2[Ap(L+1)^h]^(1/2^h), and Ap(L+1)^h≤p². This proves a/D<3/2^h on the specified actual inputs.

For the proposed η=[A·2^(h+4)(h+1)]^(−4^h), its logarithmic reciprocal is O(h4^h), so the maximum of the stated p thresholds has log O(h²4^h), with constants depending on fixed A and κ. Choosing h as large as this permits yields a/D=O(loglog p/sqrt(log p)). This asymptotic inversion has been checked. The quantitative event argument, rather than compactness alone, supplies the effective η. Actual primitivity, support and the correct threshold are essential to the scope.

## Direct event height bound

The director also proposed a simpler height estimate with rank k=ω(N), avoiding the virtual envelope. At a small block q^b with b≤2 use one event q at which the exact block enters; at b≥3 use entry q into saturation and exit q^b into the exact block. Order the events by size. At any event t, let X be the partial mixed index and T the product of previous event sizes. Its denominator is at most T. If there is a live block the largest live prime excludes X=κ; otherwise the completed product is a proper deficient divisor. Thus |X−κ|≥1/(AT).

For t≥4k, compare X with both the full abundant input and a proper deficient divisor obtained by deleting one power from an unprocessed block. Each absent block produces inverse-index loss at most 1/t and each live block, including a deleted power, also produces loss at most 1/t. Consequently the deficient comparison is at least X(1−k/t), while the full input is at most X/(1−2k/t). The two cases X<κ and X>κ give t<4BkT. This remains true trivially for t<4k. Starting with T=1, after n previous events T<(4Bk)^(2^n−1). Every other block contributes a factor at most b+1 to 2^n: it has one event for b=1,2 and two for b≥3. For a marked exponent a≥3, at its exit at most one marked event has preceded it, so p^a<(4Bk)^(2τ(M)). For a≤2, use its single event p and p^a≤p² to obtain the same bound. These statements require the same actual deficiency and prime-coprimality assumptions, and k is the number of marked-model input primes (Q-primes in the 105/104 application).

## Independent check of the rank-free event refinement

The director's later refinement replaces 4Bk by K=2(B+1). Take the same event definitions and assign price weight w=b to a single event q with b≤2, or w=1 to each of the two events q and q^b when b≥3. Let T be the product of past event sizes to their price weights, and let S be the sum of reciprocals of all unresolved event sizes. The same upper/lower comparisons and |X−B/A|≥1/(AT) give the strict inequality S>1/(BT+1): on the upper side, use the full nondeficient input; on the lower side, a proper deficient divisor retains completed blocks and may delete one power from an unresolved live block. The live deletion costs exactly the relative factor 1/q^b. An absent block costs at most 1/q. The elementary bound ∏(1−x_i)≥1−∑x_i applies; if S≥1 the claimed reciprocal lower bound is immediate.

Write c=B+1, K=2c. If every unresolved event in increasing order obeyed t_j≥cT2^j, then S≤1/(cT)≤1/(BT+1), contradiction. Thus some j has t_j<cT2^j and the first j events can be batched at that price. For their positive weights put m=∑w_i and R=∏(1+w_i). Expanding R−1 into elementary products, every degree-s product dominates the average of its s weights, so the degree-s sum is at least C(j,s)m/j. Therefore (R−1)/m≥(2^j−1)/j. Since c≥2 and j(j+1)≤2(2^j−1),

    (c2^j)^m ≤ (2c)^(R−1).

Inductively, if P is the product of (1+w) over all past events and T≤K^(P−1), the batch satisfies T_new≤K^(PR−1), using R≥m+1. The inequality holds for all batches, including a final truncated list.

For the distinguished event, one must not blindly charge the entire batch as already processed. Before its batch, the invariant and the batch price give

    log_K(t_mark) ≤ P−1+(j+1)/2 ≤ P·2^(j−1).

The other j−1 batch events contribute at least 2^(j−1) to their product of (1+w). If a≥3, use the exit p^a: its preceding marked entry contributes at most 2, and all other events contribute at most τ(M), giving log_K(p^a)≤2τ(M). If a≤2, the sole marked event is p, with no earlier marked event; multiplying its logarithmic bound by a≤2 gives the same conclusion. As the batch-price inequality is strict, the final bound is strict:

    p^a < [2(B+1)]^(2τ(M)).

This holds for strictly κ-primitive inputs under gcd(input,B)=1 and the actual threshold hypotheses. For ordinary odd strictly primitive abundant integers, B=2, K=6. For exact Q with 315Q strictly primitive, B=105, K=212 and gcd(Q,105)=1. The director’s all-height extension of Nielsen’s product lemma, p^a<(p+1)^τ(M), reviewed in `nielsen-all-height-audit.md`, has a different base and is weaker for sufficiently large p; the event method is closely related to earlier effective fixed-rank work cited in NI’s `105-104-effective-gap-terra.md`. No priority or novelty conclusion is asserted without checking those sources.
