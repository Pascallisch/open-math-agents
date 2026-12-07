# A two-component bound linear in the actual excess

Use the hypotheses of the [sixth-power theorem](two-block-true-shift-powers.md). Thus 0<A<B are coprime integers, p<q are distinct odd primes prime to B, P=pᵃ and R=qᵇ have positive integral exponents, Aσ(PR)−BPR=C>0, and after reducing either exponent by one the ratio lies strictly below B/A. Then

    PR < 16⁶ max(B⁶,B⁴C).

This improves the previous (16 max(B,C))⁶ dependence on C. It gives the same sixth-power bound throughout C≤B². The proof of the broader range uses the actual shift and the older denominator-only classification.

## Reduction to the ordered cubic and square

Write T=PR, D=B−A, λ=Dp−B and J=Apq−B(p−1)(q−1). As proved in the preceding note, J is a positive integer, p<2B/D, and λ≠0. If λ<0 then P<A and q<BP. Since R≤Aσ(P)+C(q−1), this gives T<(3/2+C)B³. Otherwise q<Bp/λ<2B². The exact J identity forces one of R<3Ap, P<3Aq or T<3Cpq. The last implies T<12B³C. At (4,2) the preceding proof gives T<max(96B⁶,12B³C), retaining the actual bases in this third term.

For C≥B³ the earlier [denominator-only theorem](../../../literature/two-block-denominator-eighth.md) gives T<(8B)⁷≤8⁷B⁴C outside (4,2). Hence we can assume C≤B³. For R<3Ap the other row identity gives T<54B⁵+12B³C. In the remaining branch P<3Aq, we have R<(9A²/2+C)q. If b≥3, then q²<9B²/2+C and hence

    T < 3B(9B²/2+C)² ≤ (243/2)B⁵+6BC² ≤ (243/2)B⁵+6B⁴C.

For b=1, T<3Aq²<12B⁵. For b=2 and a≤2, T<16B⁶. For b=2 and a≥5, the previous bound T<24B^(11/2) uses P<3Aq and q<Bp alone. The ordered profile (3,2) remains.

## The cubic and square at a variable shift

Suppose T=p³q²≥16⁶B⁶. At every smaller T the asserted strict inequality already holds. Since q<Bp and p<2B we have p>16B^(4/5), q>16B^(3/2) and q²≥p³. Also C≤B³<√T. Consequently

    J < Ap/q² + Aq/p³ + C/(p²q) < (B+B²)/p² + 1 ≤ 6B²/p².

Use H₀=D²p³−Aλq and U=Jp³−Aq from the [true-shift obstruction](../../../first-abundance/actual-excess-ii/seventh-crossing-true-excess.md). Its explicit condition H₀<p³ follows because

    2D(D+λ)+DJ < 8B²/p² + 4B²/q + 12B³/p³ < p.

For the last inequality use p³>64B², pq>32B² and p⁴>96B³; each summand is below p/8. The obstruction does not require q>C. It yields C>D²pq/λ. Since D>B/p and λ<Bp/q, this implies C>Bq²/p². It follows that T<Cp⁵/B<32B⁴C, proving the uniform assertion.

## Physical consequence

For any strictly primitive odd abundant N=mPR, let g=gcd(σ(m),2m) and E=σ(N)−2N. The previous [proper-deletion argument](two-block-true-shift-powers.md) supplies these hypotheses with A=σ(m)/g, B=2m/g and C=E/g. Therefore

    N < 16⁶ max(64m⁷/g⁶,16m⁵E/g⁵).

In particular if gE≤4m², then m>(g⁶N/32⁶)^(1/7). If the latter strict cofactor bound fails, one necessarily has E>g⁵N/(16⁷m⁵). The earlier sufficient condition E≤2m is included because g≤2m. Both conclusions apply to the smallest hypothetical odd weird number at every rank. None forces a subset-sum witness for every surviving large excess.

For the construction 104σ(Q)=105Q+157 use the same reduced denominator and normalization as in the previous note. There B is divisible by 105 and C≤157, so the B⁶ branch always applies, including the case of an empty complementary prime support.

The director derived the shift-linear theorem and the physical dichotomy. Nonexistence I and II independently reconstructed every case between their reviews, with independent constants at (3,2). The underlying arithmetic identities and the order of the primes are the same as in the earlier sixth-power proof. External referee verification of this extension is pending.
