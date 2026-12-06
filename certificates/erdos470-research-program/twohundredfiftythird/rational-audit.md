# Audit: repeated two-tail rational separation

Retain R252: fixed δ,E>0, H odd deficient with deficiency δ, p<q fresh, HP deficient, and exact excess E at Hp^a q^b with a,b≥2. In the L=2H−pδ<0 branch, S=σ(H)<δp, q=O_δ(p²), and the positive integer

    D=Spq−2H(p−1)(q−1)
     =S(p+q−1)−δ(p−1)(q−1)

satisfies the exact residual equations from the R252 audit.

For (a,b)=(2,4), c=Dp²−Sq is a positive integer and

    c q⁴ = S(p³−1)+E(p−1)(q−1)=O_{δ,E}(p⁴).

Consequently q/p, c, and D=(Sq+c)/p² are bounded. Along any unbounded sequence pass to constant positive integers c,D and q/p→r≥1. Multiplying by q gives

    c q⁵=(Dp²−c)(p³−1)+Eq(p−1)(q−1),
    c(q/p)⁵−D=O_{δ,E}(p⁻²).

Multiplying the exact expression for D by q and taking leading terms also gives δr²=D(1+r). The conjugate of an irrational r is negative, so it cannot satisfy c r⁵=D>0. Thus r is rational. The displayed fifth-power error and the positive derivative on r≥1 imply |q/p−r|=O(p⁻²), whereas distinct rational values q/p have distance at least 1/(bp) from r=A/b in lowest terms. Exact equality can occur for at most the one pair (p,q)=(b,A), since p,q are distinct primes. This is a contradiction for unbounded p.

For (a,b)=(4,2), the R252 min bound forces q≤Cp with fixed C=2δ+E once p is large. Put c=Dq²−Sp>0. The exchanged residual gives c=O_{δ,E}(1) and D=(Sp+c)/q²=O_{δ,E}(1). Fixing c,D on a subsequence gives

    c−D(q/p)⁵=O_{δ,E}(p⁻²),
    Dr(1+r)=δ.

Again the quadratic conjugate is negative, and rational separation excludes an unbounded prime sequence. The constants bounding c,D and the residual errors are effective; finitely many rational and algebraic root separations then give an effective p cutoff for each fixed δ,E. The L>0 branch is already bounded by R252.

These two height-pair exclusions do not themselves use E=6 or coprimality. Combined with R252's E=6, gcd(N,σ(N))=1, 3∤δ mod-3 screen, they show that only finitely many p,q occur in the doubly repeated two-tail lane, without a bound on the rank of H. For bounded p in the L<0 branch, 2H<pδ bounds H. Once H,p,q are fixed, D>0 and the displayed exact equation bound at least one of P,Q; fixing that block makes the positive exchanged residual equation determine the other. The L>0 branch was already bounded. Hence the finite remainder can be enumerated effectively. This does not assert that it is empty.

## Two further checks

In the coprime E=6, 3∤δ square-plus-fourth branch, the square base is −1 mod 3 and the fourth-power base is 1 mod 3. Since 3∤σ(H), each prime of H that is −1 mod 3 has even exponent; hence H≡1. The exact equation then gives S≡δ≡1. In either orientation D≡2 and its residual coefficient c≡1. For (2,4), the leading quadratic becomes (t−1)² and the fifth-power equation t⁵−2; the latter is nonzero at t=1 mod 3, so their integral resultant is a 3-adic unit. The exchanged (4,2) equations similarly have quadratic 2(t−1)² and fifth-power equation 1−2t⁵, also with no common root mod 3. This supplies an effective algebraic separation; it does not eliminate the bounded range.

For (a,b)=(3,2), assume q>Cp, C=2δ+E. R252 gives q≥p²/C. The residual c=Dp³−Sq is a positive integer of size O_{δ,E}(p), while D is bounded. Write h=pδ−2H>0; D=−hq+2H(p−1)>0 makes h bounded as well. With fixed h,D,

    q=[δp²−(δ+h)p+h−D]/h,     S=δp−(δ+h).

Substitution in c=Dp³−Sq gives cubic coefficient D−δ²/h. Its cancellation would leave positive quadratic coefficient 2δ(δ+h)/h, contradicting c=O(p). Thus q≤Cp for every sufficiently large solution in this orientation. This is a necessary width restriction, not an exclusion of the remaining comparable-prime branch.
