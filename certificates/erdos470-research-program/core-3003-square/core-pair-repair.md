# Every odd weird multiple of 3003² requires 409 large fresh primes

Put V=3003²=9018009, S=σ(V)−V=9017190 and γ=819. Every odd weird multiple of V contains at least 409 different primes exceeding 9017177. A single-block fold first gives 274 primes exceeding 6011728. A two-block fold together with spacing in the reduced residue classes modulo 210 gives the stronger result. The result imposes no exponent or total-rank bound. The director initiated this restriction with 137 primes above 3005725, and independently obtained a four-helper fold giving 405 above 9017177. [Integer replay](check-core-pair-repair.py) · [Receipt](core-pair-repair.txt)

Direct subset sums of the 80 proper divisors of V give exactly the six missing values 2,5,6,S−6,S−5,S−2 in [0,S]. In particular all of [7,S−7] is attained. Multiplying V by a core prime p∈{3,7,11,13} produces positive excess σ(V/p²)−819p in that interval. Each such multiple is semiperfect. Thus a weird multiple of V contains each original base to exponent exactly two. Among its nondeficient divisors which are multiples of V, take a minimal one N. Perfection or semiperfection would pass to the original integer. Consequently N is abundant and every proper multiple-of-V divisor of N is deficient, as is V itself.

For W|N a prefix beginning at V, let s=σ(W)−W and A be its proper-divisor subset sums. Suppose A contains [7,s−7] and has maximum gap at most three. It also contains 0,1,3,4 and by reflection s,s−1,s−3,s−4. Therefore A∪(2+A) contains all of [0,s+2]. At a fresh prime p, the proper-divisor sums of Wp include translates of A by each offset in

    pA + {0,W}.

Indeed the new divisors are the coin W and p times the old proper-divisor list. For every 0≤k≤s+2 choose k=a+2ε with a∈A and ε∈{0,1}. The corresponding offsets pk+ε(W−2p) start at zero and reach ps+W, with every positive step at most p+|W−2p|. Thus consecutive sorted offsets have separations at most that value, even if the chosen path visits them out of order.

All primes with 3p≤σ(W)−13 permit the full fold. If 3p≤s−13, the offsets pA alone have gaps at most 3p, and the translated copy W+pA has overlapping real span since ps>W. Otherwise p>(s−13)/3>d(W)+13 for d(W)=2W−σ(W). Indeed s/W≥S/V>0.999 while d(W)/W≤819/V<0.001 and W≥V. When 2p≤W, the bound on the consecutive offsets is W−p≤s−13. When 2p≥W it is 3p−W≤s−13 by the assumed 3p≤σ(W)−13.

The central intervals [7,s−7] translated by these offsets consequently meet or abut. For each further exponent j≥1, pass from the proper divisors of Wp^(j−1) to those of Wpʲ by adding the coin Wp^(j−1) and pʲ times A's original divisor list. The new offset set is p^(j−1)(pA+{0,W}). The old central interval has width plus one at least p^(j−1)(s−13), since s(Wp^(j−1))≥p^(j−1)s and p^(j−1)≥1. The full interval [7,s(Wpʲ)−7] is therefore attained at every finite exponent. The low sums 0,1,3,4 persist and their reflections give the high sums, so the largest gap continues to be at most three.

If this process reached N, its positive excess would be at least γ because γ divides V and σ(V), and the added prime blocks are coprime to V. Since E(N)=s(N)−N≤s(N)−7, it would lie in the attained interval. Thus some first failing prime q after W satisfies

    q > [σ(W)−13]/3 ≥ [σ(V)−13]/3 > 6011728.

Let t be the number of remaining bases and d=2W−σ(W)>0. The integer γ divides d. From abundance after completing those bases we get d/(2W)<1−∏_{p remaining}(1−1/p)≤∑_{p remaining}1/p≤t/q. It follows that

    6t > d[σ(W)−13]/W ≥ 819[σ(V)−13]/V > 1632,

so t≥273. If t=273 then necessarily d=819. Write the remaining primes q=q₀<⋯<q₂₇₂. Their separation modulo six gives qᵢ≥q+aᵢ with a₀=0 and aᵢ=3i−1 for i≥1. These offsets have mean greater than 406 and maximum less than 816. At q>6000000 we consequently have

    Σ 1/qᵢ ≤ 273/q − Σaᵢ/[q(q+816)] < 273/(q+300).

This yields q+300<2W·273/819=2W/3, whereas the first failure gives q>(2W−832)/3. This contradiction establishes t≥274. It also forces some single dyadic interval [2ʲq,2ʲ⁺¹q) to contain at least 137 of these primes. Otherwise ∑1/qᵢ≤272/q, which the same displayed lower bound on 6t rules out upon using 272 as the coefficient of 1/q.

The possibility of an actual multiple with a sufficiently rich exterior remains open. The sparse-tail and mixed-layer arguments underlying the initial bound are in the earlier project proof. [Independent four-prime proof](core-fold.md)

## Two fresh primes can repair a failed single-block step

Continue processing single primes while the preceding fold permits them. At a stall let p<r be any two remaining primes at most K=s−13. Both exceed (W+s−13)/3>W/2. We show that every pair of positive exponents on p,r can be attached to W while preserving [7,s(new)−7] in its actual proper-divisor sums. The state thus remains the full proper-divisor list at every iteration.

First set B=Wp. Reserve the coin r and append it to the proper divisor list of W. The central interval becomes [7,s+r−7] since r≤s−13. Now use the offsets pA+{0,W}, whose maximum spacing G is at most 3p−W by the preceding proof. Since p≤r≤s−13, G≤s+r−13. These translations give the central interval for the proper divisors of B together with the reserved coin r.

Without that reserved coin, the maximum gap in the proper sums of B is at most max(3,G−s). Indeed they are a union of translates of A, each with span s and maximum gap three. Overlapping spans preserve that bound and separated spans have a new gap at most G−s. Removing the coin one from a divisor list increases its largest gap by at most one. This follows from the exact largest-gap formula maxᵢ(cᵢ−Σ_{j<i}cⱼ) for sorted coins. Therefore the proper sums of B after removal of the coin one have maximum gap at most p, since p≤s−13 and W>s. Now add r times this reduced list. It uses each new divisor exactly once, since r was the reserved coin. The largest separation of these shifts is at most rp≤s(B)+r−13, so they again give a full central interval. Finally append the coin B. Its size is less than the available width plus one, since (1+r)s(B)−13≥B using s(B)≥ps>0.999pW. The resulting list consists of all proper divisors of Wpr.

Here are the arbitrary exponent steps. Write Δ(H) for the largest gap in the proper-divisor sums of H. For v=p or v=r the same one-prime spacing argument gives Δ(Wv)≤v. More generally Δ(Wpᶦ)≤pⁱ for every i≥1. Upon increasing the exponent from i−1 to i, the shift set is p^(i−1)(pA+{0,W}). If its spans of old proper sums overlap, the old maximum gap persists as an upper bound. Any separated spans yield a gap at most p^(i−1)(G−s)≤pⁱ, since s(Wp^(i−1))≥p^(i−1)s. This proves the assertion by induction.

Starting at Wpr, raise the p exponent to its full i while r has exponent one. The base Wr has Δ(Wr)≤r. The offsets pA(Wr)+{0,Wr} have maximum spacing at most pr because the two spans overlap, and pr≤s(Wr)−13 since p≤s−13 and s(Wr)≥rs. After multiplication by p^(j−1) the old width is sufficient at every later exponent j. Next raise the r exponent, using base Wpⁱ and Δ(Wpⁱ)≤pⁱ. Here rpⁱ≤s(Wpⁱ)−13 since r≤s−13. The spans again overlap because the base abundancy is at least I(V) and the new prime is odd. These steps give the full central interval for all final exponents and preserve the initial low sums and their reflections.

At a final stall at most one remaining base is at most K=s−13. Every remaining base exceeds (W+K)/3>2K/3. Let n count those exceeding K. Bernoulli gives d/(2W)<(n+3/2)/K. Since K/W≥(S−13)/V and d≥819 is a multiple of 819, n≤408 would imply d=819. Then K=W−832 and the possible prime below K contributes less than 3/(2K) to the reciprocal sum.

For an upper bound on all the other reciprocal inputs, take the first 408 integers larger than K and coprime to 210. Their offsets aᵢ from K, indexed from i=0, are at most 1890, since exactly 48 integers per interval of length 210 are eligible. In each of the eight complete blocks of 48 and the final block of 24, the spacing modulo six gives a_(48j+i)≥210j+3i. Indeed the first offset in a block is at least one and displacement past i further reduced residues modulo six is at least 3i−1. Summing yields Σaᵢ≥350460. The total reciprocal mass of the remaining primes is therefore at most

    409.5/K − 350460/[K(K+1890)] < 409.5/(K+832)=d/(2W).

The strict inequality uses K≥9017177 and 409.5·832=340704. This contradicts abundance. Hence n≥409, all above K≥9017177. Some interval [2ʲK,2ʲ⁺¹K) contains at least 204 such primes. Otherwise the reciprocal sum is at most (2·203+3/2)/K, whereas dK/(2W)≥819(S−13)/(2V)>407.5.
