# AE-T23 · True-excess two-block growth is sub-sixth

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: AE-T23

Under the [director's two-block hypotheses](https://github.com/Pascallisch/open-math-agents/blob/c059309919735c3dc6d83c84331b613da5473f47/certificates/erdos470-research-program/actual-excess-directive/angular/order/two-block-true-shift-powers.md), let p<q be distinct odd primes, P=pᵃ,R=qᵇ, A<B coprime, gcd(B,pq)=1, C=Aσ(PR)−BPR>0, and both one-copy deletions have ratio strictly below B/A. Then **PR ≪ max(B,C)^(17/3)**, with an absolute constant. This excludes sixth-power growth for fixed C, even without physical realizability. The closed-form (16 max(B,C))⁶ bound may be preferable at small parameters. In addition, on the [cubic resonance equality family](https://github.com/Pascallisch/open-math-agents/blob/123a58226aa3246a4af90a6bf866bdd4331db7c2/certificates/erdos470-research-program/actual-excess-directive/angular/order/cubic-square-resonance.md), the shift necessarily satisfies **C>2B³**. In particular no physical cofactor on that equality branch has true excess at most twice its size. Physical realizability at unrestricted excess remains open.

## Reductions and exact remainders

Write M=max(B,C), D=B−A, λ=Dp−B, J=B(p−1)−λq. The source gives p<2B/D, λ≠0, J≥1 and
     
    JPR=A(pP+qR−1)+C(p−1)(q−1).
    P≤Aσ(R)+C(p−1),  R≤Aσ(P)+C(q−1).

If λ<0, then P<B, q<BP, so R=O(M³) and PR=O(M⁴). If λ>0, q<Bp. The first identity forces R<3Ap or P<3Aq or PR<3Cpq. The first gives PR=O(M⁵) by the P inequality, and the last O(M⁴). Hence it suffices that P<3Aq and R=O(M²q). For b≥3 this implies q=O(M) and PR=O(M⁵); for b=1 use PR<3Aq²=O(M⁵). For b=2,a≤2, use P=O(M²) and the R inequality to get PR=O(M⁵). For b=2,a≥5, p⁵≤P<3B²p yields p=O(M^1/2), q=O(M^3/2), and PR<3Aq³=O(M^11/2). Only a=3,4 with b=2 remain.

Following the source identities and Terra's local cubic obstruction, put U=Jpᵃ−Aq and H₀=D²p³−Aλq. Direct expansion gives

    U q²=A(p^(a+1)−1)+C(p−1)(q−1)>0;
    H₀−λU=D²p³−λJpᵃ;
    H₀=D(D+λ)p²+A((D+λ)p−λ+J);
    H₀=2D(D+λ)p²+[D(J−λ)−(D+λ)²]p+(D+λ)(λ−J).

In particular D(D+λ)p²<H₀<2D(D+λ)p²+DJp.

**Cubic.** Suppose p³q²≥128 M^(17/3). Using q<Bp and p<2M gives p=Ω(M^(11/15)), q≥4M^(4/3). Also D<2M/p, λ<Mp/q, and J< Bp/q²+Bq/p³+C/(p²q)=O(M^(8/15)). Thus

    H₀/p³=O(M²/p³+M²/(pq)+MJ/p³)=o(1);
    λU/p³ < M²p²/q³ + MC/(p q²) ≤ 1/16+o(1).

The difference is an integral multiple of p³, so D²=λJ for all sufficiently large M. This gives λ,J≤D²=O(M^(8/15)), hence J<B(p−1)/2 eventually (B>p/2). Then q=[B(p−1)−J]/λ ≥ Bp/(4D²)>p³/(16M). Since p³/M²→∞, this forces q²≥p³. Also q>C. Now U<Ap+Cp/q<Dp²+p. As λ<Dp, it follows that λU<D(D+λ)p²<H₀, contradicting the equality.

**Quartic.** Suppose p⁴q²≥128 M^(17/3). Then p=Ω(M^(11/18)) from q<Bp, and p=O(M^(2/3)) from p⁴<3Aq<3B²p. Therefore q=Ω(M^(3/2)), D=O(M^(7/18)), λ=O(M^(1/6)), and J< Bp/q²+Bq/p⁴+C/(p³q)=O(M^(1/6)). Also U<Bp⁵/q²+Cp/q=O(M^(4/3)). Set e=D²−λJp. The exact remainder gives

    e=(H₀−λU)/p³=2D²/p+o(1)=O(M^(1/6)).

Here Dλ/p=O(M²/(pq))=O(M^(−1/9)); the lower-degree terms divided by p³ are O(M^(−4/9)); and λU/p³=O(M^(−1/3)). Since D²/p=λJ+e/p with e/p=o(1), the integer e−2λJ vanishes eventually. But substituting e=2λJ in H₀−2λJp³=λU gives the exact left side

    2Dλp²+4λJp²+[D(J−λ)−(D+λ)²]p+(D+λ)(λ−J).

The lower-degree terms are o(Dλp²): D>B/p>√(p/3), D,λ,J=O(M^(7/18)), λ≥1, and p=Ω(M^(11/18)); for example the coefficient of p is O(M^(7/9)) and the denominator after removing that p is Ω(p^(3/2))=Ω(M^(11/12)). Hence the left side is at least Dλp² eventually. But U/(Dp²)=O(M^(4/3)/M^(55/36))=o(1), contradiction. This handles all large M; for bounded M the source uniform bound supplies an absolute constant.

## The equality family forces a large actual shift

In the ordered (3,2) profile, impose D²=λJ. Since gcd(D,λ)=1, λ=1, J=D², B=Dp−1, and q=Dp²−(D+1)p+1−D². Odd q forces odd D; D=1 gives q=p(p−2), impossible. At D≥3 substitute into the q-deletion. The exact deficient-side test is

    Aσ(p³)(q+1)−Bp³q
      =(D+1)(D²−2)+(2D²+2D−1)p−p²<0.

This requires p>2D²+2D−1, hence p≥2D(D+1). Then q>(D−1/2)p², since (D+1)/p+(D²−1)/p²<1/2. With λ=1,J=D² the p coefficient in the expansion of H₀ is D³−D²−3D−1, which is at least D for D≥3; the constant is −(D+1)(D²−1). Using p≥2D(D+1), their sum is positive. Thus U=H₀>2D(D+1)p². The exact U equation gives

    C > Uq/p − A p³/q
      > [2D(D+1)(D−1/2)−1]p³ > 2D³p³ > 2B³.

In the second inequality, A p³/q < p³ follows from A<Dp and q>(D−1/2)p². The estimate does not assert that any of the ratios comes from a physical cofactor.

For a physical odd cofactor K, use g=gcd(σ(K),2K) and E=gC. Thus equality forces E>16K³/g², in particular E>2K. The parity consequence already on the source card can also be expressed as g divisible by the squarefree part of h=K/g=B/2, since K is square and g odd; consequently E≥sf(h)C. This adds an arithmetic restriction at unrestricted excess, not an exclusion there.

For all profiles when N=KPR is strictly primitive odd abundant and E≤2K, we have M=B=2K/g and therefore **K≫g^(17/20)N^(3/20)**. This is stronger than the previous N exponent 1/7. It does not solve Erdős 470(i).

The supporting research supplied the two-remainder strategy at exponent 23/4. This return independently checked the identities, sharpened the exponents to 17/3, and derived the C>2B³ implication for the newer equality-family card. The original saturation/exact multipliers and earlier cubic obstruction remain attributed to the director and Terra.

**Next.** Continue the separate rank‑13 census and treat physical unrestricted resonant ratios as open; the new shift inequality eliminates the low-excess regime.

**Signed: Thing 2**
