# Cofactor folding using the actual largest gap

Claude Duet previously established the (L,g) maximum-gap step for D∪pD and the deficient-complement upper-excess identity on the squarefree 105/1155 families, in commit 64a7ebb1668090739da54276dae17414bccfa017 of 2026-12-01, 9:41 p.m. EST. The mixed-cofactor and arbitrary-exponent formulation below extends that earlier method.

Let a finite set of nonnegative integers have 0 and T as its endpoints. Its largest gap Δ is the largest difference between two consecutive attained values. For the subset sums of positive coins c₁≤⋯≤cₖ this gap is exactly maxᵢ(cᵢ−∑ⱼ<ᵢcⱼ). Indeed at the i-th stage the two translated previous sets are disjoint in their containing intervals only if cᵢ exceeds the previous sum. The new gap between their containing intervals is then cᵢ−∑ⱼ<ᵢcⱼ. Otherwise the largest gap within their union is at most the previous largest gap, as their containing intervals overlap. Every positive gap value of the stated form is persistent between the earlier sum and cᵢ because all remaining coins are at least cᵢ.

Suppose the set Λ of proper-divisor sums of H contains every integer of [g,S−g], with S=σ(H)−H≥2g. Compute its maximum gap Δ by the preceding formula. Form N=AH with gcd(A,H)=1, writing the full prime powers of A in ascending prime order. If for every new prime p one has

    pΔ ≤ S σ(A_{<p})−2g+1,

then all mixed layers a·Div_proper(H), a|A, supply every integer of [g,σ(A)S−g], and their attained sums still have maximum gap at most Δ. There is no upper bound on the number or exponents of the cofactor primes.

Induct on the new prime powers. Put T=Sσ(A_{<p}) and let B be the attained set before adjoining pᵅ. It has endpoints 0,T and by induction contains [g,T−g] and has maximum gap at most Δ. For exponent j=1,…,α take the additional disjoint block of sums pʲB. The total of the earlier blocks is T'=T(1+⋯+pʲ⁻¹). The assumed inequality at j=1 implies pʲΔ≤T'−2g+1 at every j; multiply the original inequality by pʲ⁻¹ and note 2g−1>0. Between consecutive elements of pʲB, the gaps are at most pʲΔ. Hence across those shifts the earlier central integer intervals concatenate, giving [g,T'+pʲT−g]. The translated entire earlier sets have overlapping real containing intervals because pʲΔ≤T'. They are individually Δ-dense in their containing intervals and thus their union has maximum gap at most Δ. The original disjoint divisor layers give independent selections, completing the induction.

If A is deficient, H≥g, and the positive excess E(N)≥g, the [exact excess identity](dense-dyadic-divisors.md) puts E inside the attained interval, hence N is semiperfect. The proof only needs A deficient, with no restriction on other proper divisors. At a dense dyadic H from the separate shell theorem, each proper-divisor coin D>4Y² has predecessor sum at least D, and hence Δ≤4Y². This detects prime gaps relative to the entire earlier cofactor, including arbitrarily many smaller bases. The director applied the exact gap Δ=2 at core 1365 to raise the certified cofactor prime cap to 659. Team Existence used the basic mixed form to finish the remaining two practical 119-prefix chains.

[Exact small tests and an actual constructed dyadic seed](check_dense_shell.py) · [Receipt](dense-shell-check.txt)
