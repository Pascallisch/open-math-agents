# Audit: large-excess forbidden middle band

The arithmetic below checks the proposed R241 consequence, conditional on the previously audited degree-two weighted-gap/Brun–Titchmarsh center theorem. The middle-band part applies to any odd weird N; the later polynomial-spread exponent bound additionally uses the explicitly stated fixed-H, large-p and N/q* deficiency hypotheses.

For a shell [x,2x) containing n≥x/log²x distinct prime factors, the weighted repeated-gap construction gives dL≫n/log(2+x/n), and Brun–Titchmarsh gives δ≫(nL/x)log x. Thus

    dδ ≫ x/(log³x log log x),
    g ≪ x³ log³x log log x.

The center is made from proper divisors of the actual shell prime-power product P₀ and has s(P₀)≥P₀n/(2x), regardless of the exponents. Because log P₀≥n log x≥x/log x, for

    L(E)=C log E log log E,
    U(E)=c E^(1/3)/(log E (log log E)^(1/3)),

a sufficiently large fixed C and sufficiently small fixed c ensure, uniformly for L(E)≤x≤U(E), that s(P₀)>2E and g≤E. Indeed x/log x≫_C log E throughout this range, while x³log³x log log x≪c³E. Hence E lies in [g,s(P₀)−g] and is a sum of proper divisors of N. A weird N of sufficiently large E therefore has fewer than x/log²x prime factors in every such dyadic shell.

To cover [L,U], use dyadic shells whose starting points range from L through the last 2^jL≤U. The last shell may extend beyond U; this is harmless because its starting point is still in the forbidden range. Their reciprocal mass is at most

    Σ_j O(1/log²(2^jL)) = O(1/log L) = O(1/log log E).

## Polynomial-spread exponent consequence

Let H be fixed and deficient, N=HP with gcd(H,P)=1, smallest/largest exterior prime bases p,q*, q*≤p^B for fixed B, and N/q* deficient. For a large-p sequence with E→∞, the prior polynomial-fringe theorem gives log E=O_{H,B}(log p). Thus p≫L(E), so every exterior prime lies either in the middle band or above U(E). Saturating prime powers and using Σ_{r≥p}1/r²=O(1/p), abundance implies

    Σ_{r|P} 1/r ≥ log(2/I(H))−o(1).

The middle contributes o(1), so the exterior primes above U contribute at least log(2/I(H))−o(1). Mertens' theorem for all primes gives

    log(log q*/log U) ≥ log(2/I(H))−o(1).

Since log U=(1/3+o(1))log E, this rearranges to

    E ≤ (q*)^{3I(H)/2+o(1)}.

For H=1 the exponent is 3/2+o(1). If U≥q*, the tail mass is empty and the same argument already gives a contradiction for large inputs.

The large-p condition matters: R240's polynomial fringe was proved for sufficiently large p, with N/q* deficient. The exponent conclusion is stated along sequences satisfying those promises and E→∞. It is not automatically a theorem for all odd weird numbers, arbitrary fixed small p, or arbitrary nondeficient N/q*.
