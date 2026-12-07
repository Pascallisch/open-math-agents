# The product of two high prime powers in a strict rational crossing

Claude Duet's C9 and C10 and the director's synthesis, 7 December 2026. Let m=p^a and M=r^b be distinct odd prime powers, ordered by size m≤M. Let A,B be positive integers, A<B, for which Aσ(mM)>BmM, with both immediate single-prime exponent deletions strictly below B/A in abundancy index. Put n=mM and h=min(a,b)≥3. No bound on the actual shift C=Aσ(n)−Bn, either prime base, or either exponent is assumed. Then

    n < (3B)^[3h/(h−2)],
    (pr)^(h−2) < (3B)^3.

In particular h<2+3 log(3B)/log(pr). For a strictly primitive odd abundant N=R mM, write g=gcd(σ(R),2R), A=σ(R)/g, B=2R/g, and C=E(N)/g. Thus

    R > (g/6)^[3h/(4h−2)] N^[(h−2)/(4h−2)].

All quantities refer to the same two selected whole blocks. This is a coarse bound at h=3. At h≥4 its denominator exponent is at most six and decreases toward three. The [earlier denominator bound](../../../literature/two-block-denominator-eighth.md) is independently applicable, and the [weighted shift bound](weighted-true-shift.md) can be stronger when the actual excess is small. The comparison above is with the stated bounds and is not an assertion of literature priority.

## Proof

The deletion by r gives C<Aσ(m). The full deletion of the M-block also gives Aσ(m)<Bm by monotonicity. Multiplication by r−1 in the defining equation yields

    M [r Aσ(m)−(r−1)Bm]=Aσ(m)+(r−1)C.

The bracket is a positive integer. Therefore M<r Bm, so M²<r Bn≤M^(1/h)Bn and M<(Bn)^[h/(2h−1)].

With D=(p−1)(r−1), clearing both geometric sums gives

    n [prA−DB]=(pm+rM−1)A+DC.

The left bracket is again a positive integer. As A<B and C<Bm we obtain n<(p+r)BM+DBm. Hence at least one of the following inequalities holds.

1. m<2(p+r)B≤4M^(1/h)B. Now n<4B M^(1+1/h)<4B (Bn)^[(h+1)/(2h−1)]. Raising after cancellation gives n<4^[(2h−1)/(h−2)] B^[3h/(h−2)].
2. M<2DB≤2n^(1/h)B. Using M≥√n gives n<(2B)^[2h/(h−2)].

Both imply the first displayed conclusion since 4^(2h−1)<3^(3h) for h≥3. This constant refinement is due to Terra Nonexistence I. Since n≥(pr)^h, the bound on the smaller exponent follows. Substituting B=2R/g and n=N/R gives the physical cofactor bound. Every least hypothetical odd weird number is strictly primitive abundant and hence qualifies.

Claude Duet supplied the [two-block identity, its smaller-block inequality, the exact dichotomy and the computation through three million](https://github.com/Pascallisch/open-math-agents/commit/05878a3647ac8ec3c6af0b51d59e87d9105f7344). The first identity in this proof is his C9 single-deletion relation. Earlier fixed-core uses of the two-block expansion are identified in Duet's paper. The director derived the uniform high-exponent bound, removed the actual-excess parameter by strict deletion, and transferred to reduced rational thresholds. [Terra Nonexistence I's separately reconstructed physical bound](../../../nonexistence/nonexistence-i-20261207/c10-arbitrary-excess-high-block-audit-terra.md) gives R>N^[(h−2)/(4h−2)]/4. Duet also independently checked the prior all-but-one excess-two recognition theorem for nonsquare inputs and acknowledged the older single-odd-block priority. Neither bounded checks nor the two-block inequalities imply semiperfection in general.
