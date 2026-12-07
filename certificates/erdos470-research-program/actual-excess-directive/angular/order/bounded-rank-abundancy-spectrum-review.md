# Rational limits of bounded-rank abundancy indices

Director working note, December 7. This is a classical-type compactness observation for internal review. Compare prior fixed-rank results and the literature before attributing novelty. It does not supply a rank-uniform gap.

Fix k and a set of permitted odd primes. For integers built from at most k such prime bases the closure of the abundancy indices σ(n)/n consists exactly of products

    (σ(u)/u) · ∏_{p in S} p/(p−1),

where u is a finite permitted integer, S is a finite subset of the permitted primes disjoint from u, and ω(u)+|S|≤k. Indeed, after sorting the prime bases and taking subsequences at most k times, each base is fixed or tends to infinity. For a diverging prime p its index factor lies between 1 and p/(p−1) uniformly in its exponent. At a fixed base its exponent is fixed on a subsequence or tends to infinity. The corresponding factor is the ordinary finite contribution or p/(p−1). Conversely sending all exponents in S to infinity realizes each displayed limit.

For an odd positive numerator b coprime to an even denominator c, suppose every allowed prime is coprime to b. Then b/c cannot occur in this closure. If S is empty, a finite odd u cannot have the even reduced abundancy denominator c. If S is nonempty, its largest member P divides b u ∏(p−1) in the equality after cross multiplication. It divides none of these factors, a contradiction. Thus for each k there exists δ_k>0 separating b/c from *all* these indices, without assumptions on exponents, excess, or proximity in prime bases. Compactness follows either by the same extraction for every sequence or directly by the closure description and boundedness.

For the proposed construction b/c=105/104, all fresh and core primes must avoid 105 under the stipulated construction support. For any such Q having at most k bases, the exact target obeys 157/(104Q)≥δ_k. Hence these exact completions are finite at each rank even when the singleton gaps and all exponents are free. No effective value of δ_k is asserted here, and the theorem does not exclude a completion at any rank. A useful next investigation is to produce a usable certified δ_k, compare it with existing rank-height bounds and identify whether a meaningful inequality persists as k increases.
