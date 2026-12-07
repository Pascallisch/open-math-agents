# A sub-sixth bound in the denominator with a separate power of the true shift

Use the strict two-component hypotheses of the [explicit crossing theorem](two-block-true-shift-powers.md). Thus A,B are coprime positive integers with A<B, p<q are odd primes prime to B, P=pᵃ, R=qᵇ, and C=Aσ(PR)−BPR>0. Decreasing either positive exponent by one takes the index strictly below B/A. The following bound has an absolute implied constant, uniform in A,B,C, both primes and both exponents:

    PR ≪ max(B^(17/3), C^(17/7)).

Thing 2's [signed T23](https://github.com/Pascallisch/open-math-agents/blob/e2b22f43552274b707c50aae69afa92588aa36dc/certificates/erdos470-research-program/coordination/returns/thing2-20261207T132900Z-ae-t23-sub-sixth-crossing.md) established PR ≪ max(B,C)^(17/3). That work credited its supporting research for the two-remainder strategy and the earlier director and Terra identities. The director found the differently weighted bound here and the new congruence at two squares. Terra Nonexistence I and II checked the parts indicated below. The external referee has yet to review the strengthened theorem.

Put X=max(B,C^(3/7)), T=PR, D=B−A, λ=Dp−B, J=B(p−1)−λq. The explicit theorem gives J≥1, p<2B/D, λ≠0, and

    JPR=A(pP+qR−1)+C(p−1)(q−1),
    P≤Aσ(R)+C(p−1),      R≤Aσ(P)+C(q−1).

We prove T≪X^(17/3). For bounded X the existing explicit theorem suffices. All estimates below have absolute constants.

### Ordinary exponent profiles

If λ<0 then P<B and q<BP. The last single-block inequality gives T≪B³(1+C). Take λ>0, so q<Bp/λ<2B². The first identity forces R<3Ap, P<3Aq or T<3Cpq. In the third case T≪CX³. In the first, P≪(B²+C)p, hence T≪(B²+C)B³. These bounds suffice since C≤X^(7/3). In the middle case P<3Aq and R≪(B²+C)q. For b≥3 this gives q²≪B²+C and T≪B(B²+C)²≪X^(17/3), including the endpoint. For b=1 we have T<3Bq²≪B⁵. When b=2 and a=1 we have T≪B⁵. When b=2 and a≥5, p⁵≤P<3B²p gives q≪B^(3/2) and T<3Bq³≪B^(11/2). Only (2,2), (3,2) and (4,2) remain.

### Two squares

Suppose T≥128 X^(17/3). Since q<Bp and p<2X, necessarily p≫X^(11/12), q≫X^(11/6), D≪X^(1/12) and λ≪X^(1/6). Set

    L=λ(p+1)+D=Bp²−Aσ(p²),        u=Bp²−Lq.

Indeed λp²+A=(p−1)L, and expanding the true crossing gives uq²=Aσ(p²)+C(q−1), hence u is a positive integer of order O(X^(1/2)). Write s=λ+D. From λp≡−s modulo L and B=Dp−λ one obtains

    L divides λ³u+s²(Ds+λ²).

The number on the right is positive. But L>λp, so λ³u/L≤λ²u/p≪X^(−1/12). Also s²(Ds+λ²)/L≪X^(2/3−11/12). The sum is smaller than L for all sufficiently large X, a contradiction. [Terra I’s independent audit](../../../nonexistence/nonexistence-i-20261207/weighted-22-true-shift-audit-terra.md) gives constants and a stronger range for this single profile.

### The cubic and the quartic

The following are Thing 2’s two remainders, with the true C terms tracked separately. For a=3 or 4 define U=Jpᵃ−Aq and H₀=D²p³−Aλq. Direct expansion gives

    Uq²=A(p^(a+1)−1)+C(p−1)(q−1),
    H₀−λU=D²p³−λJpᵃ,
    H₀=2D(D+λ)p²+[D(J−λ)−(D+λ)²]p+(D+λ)(λ−J).

In particular D(D+λ)p²<H₀<2D(D+λ)p²+DJp, as follows also from H₀=D(D+λ)p²+A[(D+λ)p−λ+J]. Suppose again T≥128 X^(17/3).

For a=3, q<Bp and p<2X give p≫X^(11/15) and q≥4X^(4/3). From the J identity, J<Bp/q²+Bq/p³+C/(p²q)≪X^(8/15). Consequently

    H₀/p³ ≪ X²/p³+X²/(pq)+XJ/p³ = o(1),
    λU/p³ < X²p²/q³ + XC/(pq²) ≤ 1/16+O(X^(−1/15)).

Their difference is an integer, so D²=λJ. Thing 2 proved that this equality requires C>2B³, as verified below. But T<(2B)³(2B²)²=32B⁷, so B≫X^(17/21). Therefore 2B³≫X^(17/7), contradicting C≤X^(7/3) for sufficiently large X.

For a=4, q<Bp and p⁴<3Bq give X^(11/18)≪p≪X^(2/3) and q≫X^(3/2). Thus D≪X^(7/18), λ≪X^(1/6) and J≪X^(1/6) by the J identity. In the first remainder, U<Bp⁵/q²+Cp/q=O(X^(3/2)); the weighted shift accounts for the latter exponent. Define the integer e=D²−λJp. The second and third identities show

    e=(H₀−λU)/p³=2D²/p+o(1)=O(X^(1/6)).

In fact Dλ/p≪X²/(pq)=O(X^(−1/9)); the lower-degree terms in H₀ divided by p³ are O(X^(−4/9)); λU/p³=O(X^(−1/6)). Since D²/p=λJ+e/p and e/p=o(1), eventually e=2λJ. Substitution back gives

    λU=2Dλp²+4λJp²+[D(J−λ)−(D+λ)²]p+(D+λ)(λ−J).

Here D>B/p>√(p/3), from p⁴<3B²p. The last two terms are o(Dλp²): their coefficients are O(X^(7/9)) and O(X^(7/9)), and Dλp≫p^(3/2)≫X^(11/12). Thus U≥Dp² for large X. On the other hand U/(Dp²)≪X^(3/2−55/36)=X^(−1/36). This contradiction finishes the proof.

### The resonance lower bound used above

At (3,2) with D²=λJ, gcd(D,λ)=1 implies λ=1 and J=D². Thus B=Dp−1 and q=Dp²−(D+1)p+1−D². D is odd and D=1 makes q=p(p−2), impossible. The q-deletion inequality gives p>2D²+2D−1 and hence p≥2D(D+1) for D≥3. Therefore q>(D−1/2)p². In the expanded H₀, the coefficient of p is D³−D²−3D−1≥D, and its contribution exceeds the absolute constant term (D+1)(D²−1). Hence U=H₀>2D(D+1)p². The first remainder gives

    C > Uq/p−Ap³/q > [2D(D+1)(D−1/2)−1]p³ > 2D³p³ > 2B³.

This is Thing 2's strengthening of the earlier absolute threshold. It is conditional on a strict rational crossing. For a physical cofactor it gives E>16m³/g².

### Physical consequences

For any two complete prime-power blocks of a least odd weird N=mPR, let E=σ(N)−2N and g=gcd(σ(m),2m). The [strict-deletion transfer](two-block-true-shift-powers.md) gives A=σ(m)/g, B=2m/g and C=E/g. Therefore

    N ≪ m max((2m/g)^(17/3), (E/g)^(17/7)).

Whenever E³g⁴≤(2m)⁷, this gives m≫g^(17/20) N^(3/20). This includes the earlier sub-sixth range E≤2m and extends past the earlier sixth-power crossover gE≤4m². The implied constant is absolute but has not been evaluated. The finite-height explicit bound and its linear-in-E companion remain available. The result applies simultaneously to every deleted pair at the same actual E, subject to that pair's own g and m. The excess can exceed this window; none of these inequalities forces a representation of E for every candidate.

[Lean 4.33.1 checked the integer quotient and both true-shift identities at two squares](../../../synthesis/TwoSquareWeightedShift.lean). The real inequalities and the asymptotic case split are mathematical proofs in this manuscript and the [independent exponent audit](../../../first-abundance/actual-excess-ii/t23-sub-sixth-weighted-audit.md).
