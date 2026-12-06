# Audit: simultaneous odd orders and composite successors

Fix odd E>0. The exact equation σ(N)=2N+E makes odd N a square. For every odd output prime ℓ∤2E, the character χ_{−2E}(ℓ) is +1: modulo ℓ, 4N≡−2E and N is a nonzero square. Its fundamental conductor has a nontrivial 2-part, so for any odd m the inert half of the primes ℓ≡1 mod m is a genuine half, even when m shares odd conductor factors.

Fix the menu size k and B>0, and let W be k distinct odd orders at most (log X)^B. If each m∈W divides a candidate block's successor a+1, then at an inert ℓ≡1 mod m the φ(m) exact-order-m classes of input primes are forbidden. These classes are pairwise disjoint as m varies. Start the extra-order exclusions above t₀=exp((log X)^λ), with 0<λ<1; sieve the zero residue for primality separately from small primes onward. For large X, t₀ exceeds all menu orders squared. Siegel–Walfisz applied uniformly to moduli lcm(m,cond χ), followed by partial summation, gives each order weighted reciprocal contribution

    ((1−λ)/2) log log X + O(1)

through a fixed power of X. The O(1) and sieve constants are uniform over the menu because k,B,λ,E are fixed. Brun–Titchmarsh above m² gives the uniform weighted-log estimate needed to truncate the Selberg denominator; the same Markov truncation as R259 then yields

    #{p≤X eligible for this menu} ≪ X/(log X)^(1+k(1−λ)/2).

This uses the standard fixed-dimension upper-bound sieve and discards the finite output exceptions dividing 2E. Constants may depend on the fixed E,B,λ and menu size, not on the particular menu.

If an odd composite successor a+1≤A≤(log X)^(3/2), either it has two distinct prime divisors, giving the three distinct orders r,s,rs and O(A) menus, or it is a prime power of exponent at least two, giving orders r,r² and O(√A) menus. With λ chosen sufficiently small, the union bound is

    ≪ X [ A/(log X)^(5/2−ε) + √A/(log X)^(2−ε) ].

For A=(log X)^(3/2−η), 0<η<3/2, choose ε<η. Dyadic reciprocal summation converges; the resulting global tail need not itself be o(1/log q).

For a fixed deficient unitary core Z, let γ=2/I(Z)>1 and q be the least fresh base. Abundance requires reciprocal input mass at least (1−1/q)log γ. Quantitative Mertens up to X₀=e^(−4)q^γ leaves at least 1/log q above X₀. On successive dyadic shells use A_j=(log q)^(3/2−η)2^(−j/2). Summing the preceding menu count gives low-successor reciprocal mass

    ≪ (log q)^(−1−η+ε) + (log q)^(−5/4−η/2+ε)
      = o(1/log q),

for ε sufficiently small. The shells with A_j large enough to contain a composite successor have log scale comparable to log q. If every actual fresh successor is composite, at least a fixed multiple of 1/log q mass occurs in blocks with exponent ≥A_j up to harmless additive constants. Each contributes exponent-height per reciprocal mass at least a constant times A₀X₀ log q, so

    log B_tail ≫_{E,Z,η} q^γ (log q)^(3/2−η).

The low-mass estimate here is for the restart windows; it is stronger than the global tail convergence and should not be attributed to the latter alone. The conclusion is a conditional height bound for fixed E and Z, not a nonexistence result or a uniform bound in varying E.
