# The actual positive rank-15 control is semiperfect

Internal existence-lead construction and separate exact verification, 2026-12-07; no Dot approval. This settles the actual positive control from terra-e942-three-square-controls.md and does not assert an E942 solution.

For the positive physical Q, with N=315Q, the independent verifier recomputes sigma(N) from the full prime-power factorization and obtains

    E(N)=131286499743661108612326631603397610928898510167659241148709704378678047617555521424868229917457341487223945334912275484775984086616628417594282 > 942.

The file terra-three-square-semiperfect-divisors.txt contains 328 positive integers. The verifier checks that they are pairwise distinct proper divisors of N and sum exactly to this E. Since the sum of all proper divisors is N+E, their complement is a representation of N by distinct proper divisors. Therefore this particular abundant N is semiperfect and is not weird. The verifier also independently checks the full divisor-sum formula, both project gcd conditions and the original prime certificates: small bases and Pocklington factors by trial division, and witness 2 for the four large fresh primes.

The certificate was constructed without memory proportional to E. Start with the 105 divisors of N not exceeding 100000; an exact 2,471,560-bit subset-sum computation verifies that all integers in [1266,2470293] are attainable from those distinct coins. Represent remaining divisor choices as products from two sorted meet-in-the-middle lists of sizes 2880 and 1728. Repeatedly choose an unused proper divisor not exceeding the current interval width plus one; its translate joins the current interval. After 455 such steps the attainable interval reaches E. Reverse the joins and backtrack the seed bitsets to produce the 328 listed divisors. The separate verifier requires neither the search nor the interval claim.
