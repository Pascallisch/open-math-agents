# Audit of T23 and the 7/3-weighted two-block extension

Terra, 2026-12-07. The signed result is Thing 2's `actual-excess-directive/evidence/thing2-e2b22f435522-thing2-20261207T132900Z-ae-t23-sub-sixth-crossing.md`; the weighted scale is the director's extension. The positive modular remainder for (2,2) and its endpoint constants are from Nonexistence I's `nonexistence/nonexistence-i-20261207/weighted-22-true-shift-audit-terra.md`. This note independently reconstructs the exceptional-profile signs, the resonant shift bound, the other exponent budgets, and the weighted scaling. It is an asymptotic bound with an absolute but not numerically specified constant.

Under the exact strict two-block crossing hypotheses of `actual-excess-directive/angular/order/two-block-true-shift-powers.md`, put X=max(B,C^(3/7)), so B≤X and C≤X^(7/3). With T=p^a q^b, the combined arguments give

    T ≪ X^(17/3) = max(B^(17/3),C^(17/7)).                   (1)

This uses the separately checked (2,2) modular step and the earlier denominator-only seventh-power theorem. It is not a proof of physical cofactor realizability or an odd-weird exclusion.

## Cubic and quartic signs in T23

Let D=B−A, λ=Dp−B, J=B(p−1)−λq, with λ>0 in the hard branch, and let

    U=Jp^a−Aq,
    H₀=D²p³−Aλq
       =D(D+λ)p²+A((D+λ)p−λ+J).

The exact positive-shift identity gives Uq²=A(p^(a+1)−1)+C(p−1)(q−1)>0, and H₀−λU=D²p³−λJp^a. A second exact expansion is

    H₀=2D(D+λ)p²+[D(J−λ)−(D+λ)²]p+(D+λ)(λ−J).              (2)

These identities and the quartic substitution below are checked symbolically in the accompanying script.

For (a,b)=(3,2), assume T≥128X^(17/3). From p<2B and q<Bp one gets p≫X^(11/15), q≥4X^(4/3), D<2X/p and λ<Xp/q. The exact J bound is

    J < Ap/q²+Aq/p³+C/(p²q)=O(X^(8/15)).

The estimates in T23 still hold with C≤X^(7/3): H₀/p³=o(1), and

    0<λU/p³ < X²p²/q³+XC/(p q²)
               ≤1/16+O(X^(−1/15)).                            (3)

The first 1/16 uses q≥4X^(4/3) and p<2X. For large X, (H₀−λU)/p³ is an integer of absolute value <1, so D²=λJ. Since gcd(A,B)=1, gcd(D,λ)=1; resonance forces λ=1. The positive-shift q-deletion analysis below gives C>2B³. The prior denominator-only seventh-power theorem applies to (3,2): T<(8B)^7. Therefore B≫X^(17/21), so C>2B³≫X^(17/7), contradicting C≤X^(7/3). This replaces T23's use of q>C, which need not hold on the weighted scale.

For (a,b)=(4,2), the same high-product assumption gives p≫X^(11/18), p=O(X^(2/3)), q≫X^(3/2), D=O(X^(7/18)), λ,J=O(X^(1/6)). From the exact U identity,

    U < Ap⁵/q²+Cp/q = O(X^(3/2));

in particular Cp/q is the dominant new bound. Put e=D²−λJp. The expansion (2), Dλ/p=O(X^(−1/9)) and λU/p³=O(X^(−1/6)) imply e=2D²/p+o(1). Since D²/p=λJ+e/p and e=O(X^(1/6)), the integer e−2λJ is o(1), hence equals zero for sufficiently large X.

Under e=2λJ the exact left side H₀−2λJp³ is

    2Dλp²+4λJp²+[D(J−λ)−(D+λ)²]p+(D+λ)(λ−J).              (4)

The lower-degree terms are o(Dλp²): from p⁴<3B²p and λ>0, D>B/p>sqrt(p/3); D,J,λ have the bounds above. Thus (4) is at least Dλp² eventually. But U/(Dp²)=O(X^(3/2−55/36))=O(X^(−1/36)), so λU is smaller, contradicting (4)=λU. The difference identity behind (4) is an exact multiple of D²−λJ(p+2); no sign reversal is used.

## Resonant C>2B³

If (3,2) has D²=λJ, coprimality gives λ=1, J=D², B=Dp−1 and q=Dp²−(D+1)p+1−D². Odd q forces odd D; D=1 gives composite or repeated-base q=p(p−2), so D≥3. The strict q-deletion equals

    (D+1)(D²−2)+(2D²+2D−1)p−p² <0,

forcing p≥2D(D+1). Consequently q>(D−1/2)p². Substitution in (2) gives U=H₀>2D(D+1)p²: its p coefficient is D³−D²−3D−1≥D and dominates the negative constant. The exact U equation then yields

    C > Uq/p−Ap³/q
      > [2D(D+1)(D−1/2)−1]p³
      > 2D³p³ > 2B³.

All inequalities are strict, including D=3. The checker also independently expands C−2B³ after D=3+w and p=2D(D+1)+z and obtains a polynomial with 24 strictly positive coefficients. This is a rational-crossing consequence; an actual cofactor is not assumed.

## Remaining weighted branches and physical scale

The positive one-block identities bound each marked power by A times the other block's divisor sum plus C times its base minus one. For λ<0, P<B, q<BP and this gives T=O(X^(16/3)). For λ>0 the exact J identity forces Q<3Ap or P<3Aq or T<3Cpq. The third and first cases are O(X^(16/3)). In the second, b≥3 gives q^(b−1)<(9A²/2+C), so T=O(X( X²+C )²)=O(X^(17/3)); b=1 gives O(X⁵), and b=2,a≥5 gives O(X^(11/2)). For b=2,a≤2, the a=1 case is O(X⁵); the a=2 case is exactly the Nonexistence I modular argument, whose hypotheses, positive remainder, divisibility and displayed endpoint constants were checked. These cases plus cubic and quartic prove (1). The exponent 7/3 is the endpoint of this *particular* b≥3 estimate; no optimality is asserted.

For N=mPQ physically, put g=gcd(σ(m),2m), B=2m/g, C=E/g. The inequality C≤B^(7/3) is exactly

    E³ g⁴ ≤ (2m)⁷.

Under it X=B and (1) gives m≫g^(17/20) N^(3/20). The square-cofactor resonance's C>2B³ implies E>16m³/g²; its squarefree-factor consequence remains as in T23. The general E³g⁴>(2m)⁷ region remains open to this cofactor transfer.

The accompanying `t23-sub-sixth-audit-check.py` verifies the symbolic identities, positivity polynomial and exponent arithmetic; `t23-sub-sixth-audit-check.out` records its result. These checks do not replace the asymptotic comparison or constitute a Lean kernel proof.
