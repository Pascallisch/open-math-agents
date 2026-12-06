# Exact interval-row reach and circular gaps by Euclidean floor sums

The [arbitrary-threshold partition of Dot](../threehundredthirtyseventh/dot-multiple-coin-threshold-rows.md) allows multiple usable coins per row. Suppose the proper divisors of an odd abundant integer supply three disjoint rows with independently attainable coefficient intervals
\[
  [z_0,z_0+L],\quad b[i_0,i_0+B],\quad c[j_0,j_0+G],
  \qquad (b,c)=1 .
\]
An explicitly represented auxiliary sum \(F\) must use no coin from the three selected rows. The rows can arise from Dot's two cuts of distinct prime-power bases or from any other certified divisor partition. Translate an actual excess target \(E\) by \(F+z_0+bi_0+cj_0\), obtaining \(t\). If \(t<0\) the test fails. Otherwise we give an exact decision and witness for
\[
                     t=z+bi+cj,\quad
                     0\le z\le L,\quad 0\le i\le B,\quad 0\le j\le G.
\]
This is exact for the given interval subproblem, not necessarily for the full divisor-sum set. It requires no bound on the prime rank and no common width among the intervals.

## A target-specific test and witness without scanning coefficients

A possible \(j\) lies in
\[
 J=[\max(0,\lceil(t-bB-L)/c\rceil),\min(G,\lfloor t/c\rfloor)].
\]
Within this integer interval, \(x=t-cj\) lies in \([0,bB+L]\). We need precisely \(x\bmod b\le L\), where the principal residue is used. This is sufficient because taking \(i=\min(B,\lfloor x/b\rfloor)\) yields \(0\le x-bi\le L\). The clamp matters when \(L\ge b\). An empty \(J\) fails, and when \(L\ge b-1\) every \(j\in J\) succeeds.

Otherwise write \(j=j_{\min}+h\) and \(r=(t-cj_{\min})\bmod b\). Membership reduces to counting the orbit residues \(ch\bmod b\) in the closed circular interval \([r-L,r]\), splitting it into two intervals if it wraps. Only the first \(\min(|J|,b)\) terms can be needed because \(c\) is a unit. For an orbit prefix of length \(n\), the number of residues strictly below \(y\) is
\[
 n-\big(F(n,b,c,b-y)-F(n,b,c,0)\big),\qquad
 F(n,b,c,d)=\sum_{h=0}^{n-1}\left\lfloor\frac{ch+d}{b}\right\rfloor .
\]
The identity follows by writing each \(ch\) as a multiple of \(b\) plus its principal residue. The difference of floors is exactly the indicator that this residue is at least \(y\).

To compute \(F(n,b,c,d)\), first extract the integer quotients of \(c,d\) by \(b\), contributing \(\binom n2\lfloor c/b\rfloor+n\lfloor d/b\rfloor\). With \(c,d\) reduced, write \(cn+d=kb+\rho\). If \(k=0\) the remaining sum is zero. Otherwise lattice-point transposition gives the remaining sum as \(F(k,c,b,\rho)\): for each height \(1\le v\le k\), there are \(\lfloor(cn+d-vb)/c\rfloor\) indices in the old row. Summing over \(v\) and reversing the order proves the recurrence. The modulus decreases by the Euclidean algorithm. Thus a decision takes logarithmically many Euclidean steps in the modulus, and bisection on the allowed prefix recovers a particular admissible \(j\) with logarithmically many such counts. There is no Cartesian enumeration. After choosing the three coefficients, their respective coin representations must still be supplied by the original interval certificates.

## Exact cyclic gaps and a useful inner band

For \(0<k<b\), let \(u\) and \(v\) be the least positive residues among \(jc\) and \(-jc\) modulo \(b\), for \(1\le j\le k\). Call their unique realizing indices \(P,Q\). The circular gaps of \(0,c,\ldots,kc\pmod b\) have lengths and multiplicities
\[
 (u,k+1-P),\quad (v,k+1-Q),\quad (u+v,P+Q-k-1).
\]
Merge equal lengths and omit zero multiplicities. At \(k=0\) the sole gap has length \(b\). This is a constructive form of the classical three-gap result for a rational rotation.

Indeed \(P+Q>k\), since the residue at their sum would otherwise contradict minimality of either signed residue, or be zero with positive index below \(b\). From index \(i\), the clockwise successor is \(i+P\) when in range and \(i-Q\) when that is in range. These two cases cannot both apply. In the first case a shorter negative-direction jump with gap \(\delta<u\) would, by adding its positive index magnitude to \(P\), give a positive gap \(u-\delta<u\) at index at most \(k\); positive-direction jumps already have gap at least \(u\). The second case is symmetric. In the remaining indices \(i+P-Q\) is in range with gap \(u+v\). A smaller positive-direction candidate has index increment \(d<P\), with gap \(\delta>u\); the difference \(P-d\) would realize a negative distance \(\delta-u<v\). A smaller negative-direction candidate is excluded symmetrically. Counting the three index ranges gives the formula. The smallest residues are obtained by floor-sum counting and bisection; their indices then follow by the modular inverse of \(c\) or \(-c\). Thus computing the gap histogram uses no explicit orbit enumeration.

If the maximum gap for \(h+1\) consecutive orbit points is at most \(L+1\), any window \(J\) of at least \(h+1\) indices covers the target. For example, put \(W=bB+L\), suppose \(h\le G\) and \(W\ge c(h+1)-1\). Every integer in
\[
                     [ch,\ W+c(G-h)]
\]
is in the rectangle. For such \(t\), the uncapped endpoints satisfy \(\lfloor t/c\rfloor-\lceil(t-W)/c\rceil\ge h\). The two displayed bounds on \(t\) ensure respectively \(\lfloor t/c\rfloor\ge h\) and \(\lceil(t-W)/c\rceil\le G-h\); clipping therefore still leaves at least \(h+1\) indices. The symmetric band comes from interchanging the marked rows. Outside both simple bands, or when a complete circular cover fails, the same floor-sum test decides the exact target without insisting on coverage of every residue.

This refines the [R226 circular-row and rational-grid methods](../twohundredtwentysixth/cyclic-residue-rows.md) by handling unequal coefficient intervals, computing the exact gap rather than a bound, and recovering a single feasible target even when there is no complete cyclic cover. The missing global step is still producing suitable intervals and auxiliary coins at the actual excess.

## First-abundance control and reproducibility

Take \(N=15015\), \(E=2226\), and the existing disjoint auxiliary \(F=2142=33+55+91+143+455+1365\). The proper-divisor sumset of \(H=15\) contains \([3,6]\). With \(b=13,c=7\), the normalized target is \(t=21\), and the maximum gap at \(k=3\) is 6, larger than the covering limit 4. Nevertheless the arithmetic inverse returns \((z,i,j)=(1,1,1)\) (it also admits \((0,0,3)\)). The first witness is
\[
                     2226=2142+4+13\cdot4+7\cdot4,
\]
with the coefficient 4 represented by \(1+3\) in each row. Both marked rows genuinely use two coins in this representation. This is a positive semiperfect control, not a candidate odd weird number.

The [exact Python replay](exact-row-rotation.py) checks 37,128 literal floor sums, 14,750 circular gap histograms, 254,000 full rectangular decisions, 4,130 guaranteed complete bands, and a 128-bit orbit with known gap lengths. The First Abundance specialist independently audited the argument and checked 200,041 rotations through modulus 100, including the edge control. Credit Dot for the antecedent arbitrary-threshold partition and the First Abundance specialist for the independent audit. The director derived and checked the Euclidean decision, explicit histogram and local window synthesis.
