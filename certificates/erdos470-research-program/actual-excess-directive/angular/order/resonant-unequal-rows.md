# Unequal divisor rows represent the true excess in five resonant families

Consider any physical odd cofactor m and distinct fresh odd primes p<q in the normalized D=3 cubic-square equality of the [strict-crossing manuscript](cubic-square-resonance.md). Write N=mp³q², g=gcd(σ(m),2m), h=m/g=(3p−1)/2, A=σ(m)/g=3p−4, q=3p²−4p−8 and E=gC, with C=72p³−p²−297p−228. The equality makes g odd, so g divides m. All hypotheses concern the same integer. For any one of

    H = 175, 245, 385, 455, 715,

H dividing h guarantees that N is semiperfect. All other factors and all their multiplicities are unrestricted within the hypotheses. In particular when g=1 the cofactor h=m is square, so 35|m suffices. This closes these conditional classes even without an upper bound on the true excess.

## Proof

Use the six disjoint divisor rows with exterior multipliers 1,p,p²,p³,q,pq. A digit written below is in units of g. Each sum k of distinct divisors of H gives a physical digit gk, using the core coins gd for d|H. The full core row sums to σ(m)=gA. Thus A−k means take the complement in that row. A digit h+k uses the core divisor m together with the small coins, and A−h−k omits those coins and m. Where h occurs the small coins used are strictly below H, hence distinct from h even when h=H. The other five rows permit the same core divisor to be reused because their exterior multipliers are different. Every coin used is proper in N since every displayed row omits at least one copy of q.

| H dividing h | 1 | p | p² | p³ | q | pq |
| --- | --- | --- | --- | --- | --- | --- |
| 175 | A−188 | A−218 | h+13 | 48 | h+5 | 6 |
| 245 | 96 | A−55 | A−h−84 | 42 | h+41 | 8 |
| 385 | A−184 | A−132 | 53 | 18 | 5 | 18 |
| 455 | A−216 | A−196 | 41 | 36 | 1 | 12 |
| 715 | A−224 | A−288 | 0 | 69 | 0 | 1 |

For example, with H=385 the six small selections have sums 184,132,53,18,5,18. The [literal subsets for all five rows of the table](resonant-unequal-rows.out) can be checked using only divisors of H. Each row of the table is a polynomial identity after substituting A,h,q: its weighted sum is C. For the last three, set the q and pq digits to u and v. The remaining four digits are A−(224−8u), A−(296−4u−8v), 4v−3u−4 and 72−3v. The first two identities use h as a separate divisor. The [exact verifier](resonant-unequal-rows.py) checks the four polynomial coefficients, the cancellation of the degree-four term and the literal disjoint selections. Scaling by g represents E; complementing all proper divisors represents N.

The director derived these identities while investigating Nonexistence II's [obstruction to equal digits in the 1 and q rows](../../../first-abundance/actual-excess-ii/resonant-cubic-short-packet-obstruction.md). That obstruction remains valid in its stated regime. Unequal digits give a different representation. Nonexistence I derived additional restrictions on h. Whether all remaining cofactors admit such a representation, or any physical cofactor with the exact resonant ratio exists, remains open. External referee review is pending.
