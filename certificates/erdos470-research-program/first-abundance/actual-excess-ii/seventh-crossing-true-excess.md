# True excess in the seventh-power (3,2) crossing

Terra, 2026-12-07. This is an exact-E supplement to the director's two-block crossing proof and rational examples in `literature/two-block-denominator-eighth.md`; it does not claim that the representative rational cofactors are realized by physical odd integers, or exclude all physical (3,2) inputs.

Let A,B,p,q,C be positive integers with D=B−A>0, and suppose

    Aσ(p³q²)−B p³q²=C,
    λ=Dp−B>0,  J=Apq−B(p−1)(q−1)>0.

For the divisor-sum identity use distinct primes p,q. In a physical split N=H p³q², take g=gcd(σ(H),2H), A=σ(H)/g, B=2H/g; then C=E(N)/g is the true positive excess divided by g, and C≤E(N). The calculation does not need a bound on the rank of H.

Put U=Jp³−Aq. Multiplying the true equation by (p−1)(q−1) yields the exact identity

    Uq²=A(p⁴−1)+C(p−1)(q−1)>0.                               (1)

Thus a high-product crossing requires Jp³ to exceed Aq by the specified positive integer U; the term C is the actual excess term, not an independent approximation error. As in the source, define

    H₀=D²p³−Aλq
      =D(D+λ)p²+A((D+λ)p−λ+J)>0.

Eliminating λq with J=B(p−1)−λq gives

    (D²−λJ)p³=H₀−λU.                                        (2)

## An unrestricted actual-C obstruction in a precise region

Suppose in addition q²≥p³ and H₀<p³. The right side of (2) is an integer multiple of p³ strictly less than p³, so it is nonpositive: λU≥H₀. From (1),

    U < Ap + Cp/q.

Since A=Dp−(D+λ)<Dp and H₀>D(D+λ)p², it follows that

    C > D² p q/λ > Dq.                                       (3)

This needs no fixed-rank hypothesis and no bound on D,λ,J. In particular fixed C excludes this entire subregion when q≥C. If q²≥p³ and q≥C instead, any actual crossing necessarily has H₀≥p³. The upper bound

    H₀ < 2D(D+λ)p²+DJp

then forces the explicit parameter escape

    p² < 2D(D+λ)p+DJ.                                        (4)

For example, if D,λ,J are fixed, all sufficiently large p are excluded from q²≥p³ at fixed C. The alternative q²<p³ or the large-parameter escape (4) remains open here. There is also a clean rigidity statement: if H₀<p³ and λU<p³, (2) forces D²=λJ; with q²≥p³ and q≥C, (3) shows the stronger fact that such an input cannot exist.

## The source's representative family

For the source's formal seventh-power family p≡1 mod 12,

    A=5p−8,  B=5p−3,
    q=((5p−3)(p−1)−9)/3,
    D=5, λ=3, J=9.

Direct substitution into the exact equation gives, without asymptotic approximations,

    C=(10p⁴+394p³−449p²−657p−216)/9 > p⁴  (p≥3).           (5)

Thus C~(10/9)p⁴; a fixed true excess leaves p<C^(1/4), and in particular rules out the unbounded representative family. This does not show that every (3,2) crossing has this growth. At the source's three prime-pair examples, exact C values are respectively 25130878, 1504425351502, and 1112262001624403930989762. Their rational strict-crossing inequalities still hold. Whether their reduced ratios A/(B/2) arise from actual odd cofactors is a separate unproved condition, and no physical N is asserted.

`seventh-crossing-true-excess-check.py` symbolically expands (5), independently checks the two exact identities and both strict prime-power deletions at the three source examples, and uses no broad census. The gap between (3)–(4) and a general fixed-C theorem is precisely the region where q²<p³ or H₀≥p³ with D,λ,J allowed to grow.
