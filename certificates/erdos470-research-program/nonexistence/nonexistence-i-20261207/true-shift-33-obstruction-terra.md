# The true-shift (3,3) remainder: an exact continuous obstruction

Nonexistence I, 7 December 2026. The director supplied the L,u,J identities. This note checks them and gives a continuous algebraic control. It is not a rational crossing: p is not prime and q is generally nonintegral. Its purpose is to show that size and signs plus the exact true-shift equations do not, without arithmetic integrality, exclude the high-product region. No census was run.

Use 0<A<B, D=B−A, λ=Dp−B>0, P=p^a, L=λσ(p^(a−1))+D, u=BP−Lq>0, and J=Apq−B(p−1)(q−1). Then BP−Aσ(P)=L, while J=B(p−1)−λq. Consequently

    LJ=AB+λu.                                                    (1)

At b=3 the actual crossing remainder is

    C=u(q²+q+1)−L,
    uq³=Aσ(P)+C(q−1).                                           (2)

No replacement of C by a nominal shift occurs. For a=3, elimination modulo L of p² gives the further signed divisibility

    L | R := λ²u+λ³+Dλ²−D²λ−D³−2Dλ(D+λ)p.                       (3)

Indeed L divides λ(AB+λu) by (1), and replacing λp² by −λp−λ−D yields R. Unlike the positive remainder in the (2,2) proof, R has terms of both signs. No claim that (3) alone is sufficient to exclude anything is made.

For an explicit exact-equation control let t tend to infinity through positive reals and define

    p=t^7, D=t^3, λ=t^5, B=Dp−λ, A=B−D,
    L=λ(p²+p+1)+D, u=1,
    q=(Bp³−1)/L, C=q²+q+1−L.

All displayed relations (1) and (2) hold exactly by polynomial algebra; A,B,D,λ,L,u are integers when t is an integer, while q is generally rational and p composite. As t→∞,

    B=t^10(1−t^−5),
    q=t^12(1−t^−5−t^−7+O(t^−10)),
    C=t^24(1−3t^−5−2t^−7+O(t^−10)),
    B^(12/5)=t^24(1−(12/5)t^−5+O(t^−10)).

Thus 0<C<B^(12/5) eventually, while T=p³q³∼t^57 and T/B^(17/3)∼t^(1/3)→∞. The variable q>p and J>0 eventually (indeed (1) makes it positive). Both formal one-prime deletions are strictly below the target: the respective signed numerators are (C−Aσ(q³))/p and (C−Aσ(p³))/q, and their second terms grow as t^46 and t^31 respectively, versus C∼t^24. Here σ(p^j) and σ(q^j) denote the geometric polynomials, not divisor sums at the generally nonprime arguments.

For this family R/L∼−2t; in particular the residual expression is neither bounded in absolute value by L nor positive. The construction does not satisfy the integral quotient or prime hypotheses of the genuine theorem; it cannot refute that theorem. It identifies exactly the missing work: exploit q and J as integers, coprime input data and prime structure (or find a different positive congruence), rather than just repeat these real-variable inequalities. The conclusion persists at the endpoint C≤B^(12/5); it says nothing about whether a genuine crossing exists there.
