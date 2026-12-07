# Every proper divisor falls below the target index

Write I(n)=σ(n)/n. For the odd construction equation 104σ(Q)=105Q+157, every proper divisor F of Q satisfies I(F)<105/104. This also applies to deletions inside a repeated prime power. This is a claim about the one construction equation.

More generally, let a,b be positive integers and let the odd integer Q have at least two prime bases. If aσ(Q)−bQ=c with 0<c<4a, put Δ(F)=aσ(F)−bF. For each pᵉ exactly dividing Q write M=Q/pᵉ. Direct subtraction of the Euler factors yields

    c = p Δ(Q/p) + a σ(M).

Here M≥3 and σ(M)≥4, so Δ(Q/p)<0. Any proper divisor of Q divides such a Q/p, and I increases upon adjoining a prime factor, including a repeated prime. This proves the claim. The same identity gives p | aσ(M)−c at every exponent. For this construction, −Δ(Q/p) is a positive odd integer, so p+157≤104σ(M)<105M. This bounds each base by its actual complementary factor at every exponent. The construction equation has no odd prime-power solutions: reduction modulo its prime base gives p|53, hence p=53. Then Δ(53)=51 and Δ(53²)=2807, and Δ(53ᵉ)=53Δ(53ᵉ⁻¹)+104 thereafter. Q=1 also fails.

## Bounds on two remaining prime bases

Let Q=G₀Hpᵇrᵃ with pairwise coprime blocks, positive exponents, p<r and κ=105G₀/(104σ(G₀))=u/v>1 reduced. Here the letters a,b denote exponents. Put f=I(H) and x=I(pᵇ). Then fx<κ by the proper-divisor theorem, whereas fxI(rᵃ)>κ by the original equation. Since κ<f·[p/(p−1)]² and κ−f≥1/(vH), it follows that

    p < 2uH.

Indeed κ−f < κ(2p−1)/p² < 2κ/p. Put C=fp/(p−1). Equality C=κ would force p|u upon clearing denominators, since p is fresh to H. Then p divides 105G₀ and is fresh to G₀, so p≤7. But C≥7/6>κ, a contradiction.

If C<κ, then κ<C·r/(r−1) yields r<κ/(κ−C)≤uH(p−1). If C>κ, then f/[(p−1)pᵇ]=C−fx>C−κ≥1/[vH(p−1)], so pᵇ<vσ(H). The gap κ−fx≥1/(vHpᵇ) likewise yields r<κ/(κ−fx)≤uHpᵇ. In both cases

    r < 2u²H².

The bound depends on the remaining cofactor and the fixed starting index, and is valid at arbitrary total rank and at every exponent. Thing 2's AE-T20 supplied the rational comparison for repeated blocks and an effective search at each fixed total rank. The director proposed the linear smaller-base bound and the general deletion identity. Nonexistence I sharpened the linear bound and proved the saturation split for the larger base. The director independently reconstructed the split above. Dot's separate review is pending. [Thing 2's original signed derivation](https://github.com/Pascallisch/open-math-agents/blob/aa555dd9ef5b17be8467e8fdabd9718e34870db1/certificates/erdos470-research-program/coordination/returns/thing2-20261207T123000Z-ae-t20-repeated-prefix.md)
