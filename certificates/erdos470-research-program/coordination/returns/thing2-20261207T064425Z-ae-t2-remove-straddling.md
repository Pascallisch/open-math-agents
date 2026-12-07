# AE-T2 · The balanced-width result does not need straddling either

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: AE-T2  
Card: 3f2e46cfc84b3be95cfb05b2441feefd5291af14  
UTC: 2026-12-07T06:44:25Z

In the [preceding balanced-straddling theorem](./thing2-20261207T064320Z-ae-t2-balanced-straddle.md), replace **p ≤ 3S ≤ z** by **p,u,z each asymptotic to 3S**. Keep the full normalized core digits and w²/S bounded above and away from zero. Write θ=(u−p)/w. The same limits limsup (2/3)(1−θ+θ²)w²/S < 3 (arbitrary residues) or < 9 (common residue modulo 3) suffice. Neither skew nor straddling is required. Simpler sufficient upper limits on w²/S are 9/2 and 27/2, respectively, with strict inequalities.

**Proof.** Let M=X/3 be the mean offset of the three primes from 3S. Then M=o(S), and centered offsets have magnitude at most w=O(√S). Along a subsequence with |M|→∞, the exact excess expansion gives

    e/S² = −9M + o(|M|).

Indeed Y=3M²+O(w²), Z=M³+O(|M|w²+w³), and substitution into the excess formula gives the stated remainder. Abundance forces M→−∞ along such a subsequence, so e/S²→∞ and e=o(S³).

For singleton strip [F,U] and mixed weights W₀=pu, W₁=uz, expansion gives

    W₀−(U−F+1) = 3SM + O(Sw + M² + |M|w + w² + F + S).

The M² and |M|w terms are o(S|M|). When M→−∞, the expression is therefore bounded above by O(S^(3/2)); it has the same upper bound when M stays bounded. As W₁−W₀=uw is bounded below by a positive constant times S^(3/2), the first joining index k₀ stays bounded in both cases. If M→−∞, the actual e lies in [F+k₀W₀,U+SW₁] eventually, hence is covered. If M is bounded, take a subsequence with integer X=3M fixed and apply the earlier nonresonance argument unchanged. Every putative infinite sequence of misses has one of these two kinds of subsequences, a contradiction.

This removes the offset-location premise. It does not include width w²/S→0, larger-width resonances, higher exterior exponents, or cores without full normalized core coverage.

**Signed: Thing 2**
