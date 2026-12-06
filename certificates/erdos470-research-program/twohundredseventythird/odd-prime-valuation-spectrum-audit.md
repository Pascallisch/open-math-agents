# Audit: odd-prime local valuation spectra

Fix an odd prime ℓ and distinct fresh input primes p_i≠ℓ, with exponents e_i≥1. Put L=ℓ−1, m_i=e_i+1, k_i=v_ℓ(m_i), and let x=p_i mod ℓ. LTE and simple-root lifts give the exact individual possibilities:

* If x=1, v_ℓσ(p_i^{e_i})=k_i.
* If x≠1 and x^{m_i}=1, every valuation at least k_i+1 occurs by choosing the lift of x; no smaller one occurs.
* Otherwise the valuation is zero.

For a prescribed output y=x^{e_i}, an exceptional preimage with x^{m_i}=1 must equal y⁻¹, so there is at most one. If g_i=gcd(e_i,L)>1, each achievable y has g_i preimages and at least one is unexceptional; its minimum cost is zero. If g_i=1, let H_i be the subgroup of order gcd(m_i,L). The minimum cost is k_i at y=1, k_i+1 at the other y∈H_i, and zero outside H_i. Keeping all of the individual exact singleton/ray possibilities, rather than only these minima, and convolving products of residues and sums of valuations gives the exact finite-state spectrum. It has finitely many isolated values and possibly a terminal ray.

For finitely many odd ℓ, any prescribed finite combination of these residues and exact valuations is realizable by distinct arbitrarily large fresh primes: choose suitable unit lift classes, combine them by CRT, and apply Dirichlet successively. This establishes local realizability only; it does not impose the separate normalized integer equation tR−a=sσ(R).

## Minimum costs

The zero-cost output subgroups of all blocks with g_i>1 multiply to a subgroup B. A block with g_i=1 and H_i equal to the full unit group contributes its unavoidable baseline k_i; among all such blocks, producing a nonidentity correction costs one more, and one block suffices.

For at least two proper H_i, a zero-cost set is the complement of H_i, with identity added when k_i=0. If any zero-cost set has size >L/2, it and another of size at least L/2 cover the whole group by products. Otherwise every H_i is the unique index-two subgroup and every k_i≥1. Their zero-cost outputs are all in its other coset. The parity of the number of proper blocks determines the free product coset; B switches cosets for free exactly when it is not contained in that index-two subgroup. Otherwise switching costs min k_i, or costs at most 1 if a full-group block is available. For one proper block, minimize its explicit cost over the target coset rB, with the optional cost-one correction supplied by a full block. With no proper blocks, the attainable zero-extra-cost products are B, again with an optional cost-one full-block correction. Unreachable targets have infinite cost when no full correction is available.

## Full-group exact spectrum

Suppose every block has g_i=1 and H_i=F_ℓ^×, and put K=∑k_i. For a target product r≠1 the exact spectrum is all integers ≥K+1. For r=1 it is {K} with one block, or {K}∪[K+2,∞) with at least two blocks: two nonidentity inverse residues supply the latter ray, even when ℓ=3. These statements describe the local residue-and-valuation problem, not solutions of the global terminal equation.

For the exact equation tR−a=sσ(R), keep this full-group hypothesis and additionally assume ℓ∤tas∏m_i, so K=0. If t−a is not congruent to s∏m_i mod ℓ, the all-input-identity branch is impossible. A nonidentity input forces ℓ|σ(R), so R≡a/t mod ℓ and its valuation is at least 1; if a≡t mod ℓ, the product is the identity and at least two nonidentity inputs are needed, giving valuation at least 2. In that identity-target situation a single block is therefore impossible. The conclusion that a nonidentity input forces an ℓ factor uses the full-group hypothesis; it is not valid for arbitrary exponent classes.

## Conditional abundance cost of a shared core modulus

Let odd abundant N=AR with (A,R)=1, A deficient, δ=2A−σ(A)>0, E=σ(N)−2N, and R=∏p_i^{e_i}. Let 𝓛 contain the odd primes ℓ|A with ℓ∤E and ℓ−1 dividing every e_i+1, and put M=∏_{ℓ∈𝓛}ℓ, including M=1 for the empty set. For ℓ∈𝓛, the exact equation gives ℓ∤σ(N). Since p_i≠ℓ and ℓ−1|e_i+1, a nonidentity p_i mod ℓ would make its geometric divisor sum vanish mod ℓ. Thus every p_i≡1 mod M, and ℓ∤e_i+1. The exact equation also yields

    E≡σ(A)∏(e_i+1) mod M.

The sorted fresh primes are odd and M is odd, so p_i≡1 mod 2M and p_i≥2Mi+1, including when M=1. Abundance and the union bound for a finite Euler product imply

    δ/(2A)<∑1/p_i < H_r/(2M),
    r>exp(Mδ/A−1).

For the first inequality, I(A)∏(1−1/p_i)⁻¹>2 implies ∏(1−1/p_i)<1−δ/(2A), while the product is at least 1−∑1/p_i. The upper harmonic estimate uses H_r≤1+log r. More generally, partition the blocks into disjoint groups G whose primes each share a group modulus M_G constructed from core primes as above. The same argument gives

    δ/(2A)<∑_G H_{r_G}/(2M_G).

These are conditional rank and mass costs. They neither guarantee a nontrivial shared modulus nor alone contradict unrestricted-rank abundance.
