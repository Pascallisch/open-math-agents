# Audit: distribution-free polynomial-fringe consequence

Fix odd deficient H≥1 and B≥1. Let N=HP be odd abundant, gcd(H,P)=1, with smallest and largest exterior prime bases p and q*≤p^B, and suppose N/q* is deficient. Exponents are arbitrary. The conclusions below are asymptotic for fixed H,B and do not require N to be strictly primitive in every other prime direction.

Abundance gives log I(P)>c=log(2/I(H))>0. Saturating each prime-power factor gives

    c < log I(P) ≤ Σ_{r|P} −log(1−1/r) ≤ 2Σ_{r|P}1/r.

If every dyadic shell [2^j p,2^{j+1}p] contained fewer than (2^j p)^0.9 exterior bases, their total reciprocal sum would be O(p^−0.1), a contradiction. Hence some [x,2x] contains n≥x^0.9 bases. Apply the independently audited dense-shell construction to their **entire actual prime powers**. Two amplifications suffice because 2·0.9−1+2(3·0.9−2)=2.2>2, so K=3 and the proper P₀ center has

    g=O(x⁴),      s₀≫P₀n/x,      P₀≥x^n.

Here p≤x≤q*≤p^B. The initial center width is eventually larger than q*g, because q*≤x^B and P₀≥x^n dominates every fixed power of x. Every remaining fresh prime-power row therefore fits by the optional-fold criterion. The attained upper endpoint is at least σ(P/P₀)(s₀−g)≫P n/x. The construction stays inside proper divisors even for H=1: every selected row coin retains a proper P₀-divisor factor.

Let a=v_{q*}(N). Deficiency of N/q* and the exact index ratio imply

    E/P < 2H/[q* σ(q*^{a−1})] ≤ 2H/q* ≤2H/x.

Since n→∞, the attained upper endpoint exceeds E for large x. Thus any E≥g is represented, and a weird N in this promised regime must satisfy

    0<E<g=O(x⁴)=O_{H,B}(p^{4B}).

## Factored-input decision scope

The same reciprocal estimate gives a stronger counting bound: if m=ω(P), then

    c < Σ_{r|P} 1/(r−1) ≤ m/(p−1),

so m>c(p−1) and log N≥m log p. Consequently p and the low-fringe upper bound p^{4B} are polynomially bounded in log N for fixed H,B. Given the factorization and the stated promises, compute E exactly. The high-excess region is semiperfect by the interval theorem. In the low-excess region, enumerate divisors d≤E, retaining only proper divisors, and solve exact subset sum with a bitset of length E+1. Even the simple loop over all integers d≤E with exact divisibility tests runs in time polynomial in log N; alternatively, bounded exterior factor count gives a factorization-based enumeration.

The decision statement is for sufficiently large p in this promised, factored-input regime. It does not solve factorization, certify the input promises for free, or apply automatically to arbitrary odd weird numbers whose designated N/q* predecessor may be nondeficient. The finite p threshold and constants belong to the constructive dense-shell proof.
