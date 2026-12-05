# Audit of the growing odd-prime order sieve

Let χ be a fixed quadratic character with conductor f. For each odd prime v such that χ is nontrivial on the unit classes n≡1 mod v, exactly half the primes in that progression are χ-inert. This condition is automatic for all odd v in the C231 fixed-kernel application with K squarefree and coprime to 77, since the character contains both independent ramified prime factors 7 and 11 and at least one differs from v. For a general character, primes v|f may need to be excluded: χ_{−3} is identically +1 on primes ℓ≡1 mod3, so its v=3 branch has no additional half-dimension. A finite exceptional set cannot simply be absorbed unless each exceptional branch is separately controlled.

For X large, v≤(log X)^(1/8), z=X^(1/4), y=z^c with a sufficiently small absolute c>0, sieve q>y using ν(ℓ)=1+(v−1)1_{χ(ℓ)=−1, ℓ≡1 mod v} for ℓ≤y. These are the zero class plus the v−1 primitive v-th roots. One always has ν(ℓ)<ℓ. The elementary additive large sieve gives

    #{q≤X surviving} ≤ (X+z²)/G(z) + O(y),
    G(z)=Σ_{d≤z} μ²(d) ∏_{ℓ|d} ν(ℓ)/(ℓ−ν(ℓ)).

For the product measure with inclusion probability ν(ℓ)/ℓ, the expectation of log d is Σ_{ℓ≤y}ν(ℓ)logℓ/ℓ. The base one-class sum is O(log y). For extra classes at ℓ≤v², upper-bounding by all integers ℓ=1 mod v gives O(log² v). Above v², Brun–Titchmarsh and partial summation give O(log y) uniformly after multiplying by v−1. Since log²v=o(log y) uniformly in the indicated range, choosing c small enough ensures the expected log d≤(1/2)log z. Markov therefore shows that at least half the complete Euler product lies at d≤z.

For the lower bound take t₀=exp((log X)^(1/4)). For t≥t₀ the modulus lcm(f,v) is at most f(log t)^(1/2). Uniform Siegel–Walfisz in its standard fixed-power range, summed over the O_f(1) inert classes above 1 mod v and multiplied by v−1, yields

    (v−1) Σ_{t₀<ℓ≤y, χ(ℓ)=−1, ℓ≡1 mod v} 1/ℓ
       ≥ (3/8)loglog X − O_f(1).

The lost quarter comes from loglog t₀=(1/4)loglog X; the 1/2 is the inert density. The fixed scale factor c in y changes only the O_f(1) term. Alongside the ordinary Mertens factor, the Euler product is ≫_f(log X)^(11/8), so G(z) has this lower bound uniformly in v. The large sieve gives O_f(X/(log X)^(11/8)) survivors per v, and the crude union over at most (log X)^(1/8) orders gives O_f(X/(log X)^(5/4)). Thus the union in which v may vary with q subject to v≤(log q)^(1/8) has convergent reciprocal sum. Constants are generally ineffective because of Siegel–Walfisz; no explicit computable cutoff is claimed.

The displayed additive-sieve denominator and its Markov treatment have a closely matching prior project antecedent in `../nonexistence/odd-excess-height.md`, especially the paragraph beginning “For completeness take ν_b”, and the C231 fixed-order special case is `c231-fixed-exponent-sieve-audit.md`. A primary additive large-sieve reference is [Montgomery–Vaughan, *The large sieve*, 1973](https://doi.org/10.1112/S0025579300004708), Corollary 1, (1.7)–(1.8). This is a count of admissible prime bases, not a solution of the exact excess equation; exponent-plus-one with no allowed small odd prime remains outside the sieve.
