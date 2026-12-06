# Height-unrestricted restrictions when the singleton has \(q+1=27\cdot2^u\)

Consider the shared-supplier excess-two lane
\[
 N=qH,\qquad H=\prod_{p\mid H}p^{e_p}>1,\qquad
 e_p\text{ positive even},\quad q\nmid H,\quad
 p+1\mid q+1,\quad q+1=27\cdot2^u ,
 \qquad \sigma(N)=2N+2,
\]
where \(q,p\) are odd primes. The [previous supplier theorem](../twohundredeightieth/two-output-excess-two.md) gives \(u\ge7\) and eleven specified receiver bases. Indeed the common quotient has at most two distinct primes here. Without any height cap, the new results are
\[
 q\ge62257761248769736703,\qquad \omega(H)\ge18,
\]
and \(191,383,431,6143,6911,8191\) must all divide \(H\), in addition to the eleven previously forced bases. This is a conditional exclusion of a range of singleton suppliers and a restriction on the remainder, not a conclusion for all \(v_3(q+1)\) or all odd weird numbers.

## Exact index, coprimality and boxes

Since \(q\) is a fresh singleton, the exact equation is
\[
 I(H)=\frac{2q}{q+1}+\frac{2}{(q+1)H},\qquad I(H)<2.
\]
The strict upper bound uses \(H>1\). Exact excess two also gives \(\gcd(N,\sigma(N))=1\). For any two distinct present primes \(p,r\), either \(p\equiv1\pmod r\), in which case \(r\mid e_p+1\) is forbidden, or \(\operatorname{ord}_r(p)\mid e_p+1\) is forbidden. Any even order is automatic because \(e_p+1\) is odd. The computation obtains each necessary order by division of \(r-1\) and exact modular powers. It does not assert these tests are sufficient.

Given a finite selected support, use the first allowed even height as the floor for each \(p\). The exact products of index factors at these floors are lower bounds; any unfixed height uses \(p/(p-1)\) as an upper factor. A force-present block not yet decided contributes only its safe bounds. Including every possible remaining block gives an upper bound on the still undecided support. At a height step, fix one block at its permitted floor or raise the floor to the next permitted even height. These two branches partition every allowed height, including the entire unbounded higher part. The floors' product \(H_{\min}\) is a lower bound on the actual \(H\).

For a fixed \(q\), reject whenever the index upper bound is at most \(2q/(q+1)\), the lower bound is at least 2, or the lower bound exceeds \(2q/(q+1)+2/[(q+1)H_{\min}]\). Fully fixed survivors undergo the exact equation check. The depth guard in the program would retain a box rather than prune it. Thus a zero retained-box and zero hit result is required for exclusion, not merely the absence of hits up to a selected maximum height. There were zero retained boxes for all four fixed suppliers checked here.

## Ruling out all smaller suppliers

For \(u=7,\ldots,28\), exact trial division of \(27\cdot2^u-1\) gives just
\[
 q=6911,\ 27647,\ 442367,\ 7247757311 .
\]
Every receiver at such a \(q\) is a prime \(p=2^a3^c-1\) from the rectangle \(1\le a\le u\), \(0\le c\le3\), \(3<p<q\), and every such allowable prime is included. The tests just described, including the forbidden outputs to \(q\) for the receivers, exclude all four. Explicit proper factors of \(27\cdot2^u-1\) for \(u=29,\ldots,36\), in order, are \(7247,37,5,179,19,311,5,11\). There is no assumption about primes at \(u\ge37\), which provisionally yields \(q\ge3710851743743\).

## Unbounded \(q\), and forced additional bases

For all \(u\ge37\) keep the 27 possible receiver primes with \(p+1\le B=10^8\) and \(p+1=2^a3^c\) with \(0\le c\le3\). No coprimality test involving the unknown \(q\) is used in this part. If \(x_c\) is the first value \(2^a3^c>B\), then the log saturation of the entire omitted tail is at most
\[
 S=\sum_{c=0}^3 \frac{2}{x_c-2},
\]
since \(1/(2^j x_c-2)\le 2^{-j}/(x_c-2)\). This includes every grid value, even composites, which can only enlarge the bound. The corresponding index factor is at most \(1/(1-S)\), and at least 1. These are exact rational bounds, not a reported prime count beyond the cutoff.

With \(Q_0=3710851743743\), every valid square cofactor satisfies \(2Q_0/(Q_0+1)<I(H)<2\). The same box procedure prunes using these two endpoints, multiplying its upper bound by the full tail cap. It retains rather than excludes low-dispersion or depth guard boxes. Every valid support/height choice must be in one of the retained boxes, even if some never contain actual solutions. Over all the retained boxes the intersection of the explicit receiver supports contains precisely the eleven previous bases and the six listed above. The minimum counted number of receiver bases is 18, not including any beyond \(B\).

## Final endpoint check

The proven 17 forced bases can now initialize the exact fixed-supplier search again, without assuming anything about \(u\ge37\) other than the previous floor. Both remaining prime suppliers \(27\cdot2^{37}-1\) and \(27\cdot2^{38}-1\) are excluded at all heights. The explicit proper divisors in the checker rule out all \(u=39,\ldots,60\) (the last has a cube factorization). Consequently \(u\ge61\) and the announced bound holds. No use of that stronger bound was made to force the six additional receiver primes.

[Exact rational program](check-v3-intervals.py) and [replay](check-v3-intervals.out). The arithmetic and safe stopping rules were checked separately by Team Nonexistence. [Audit](v3-height-interval-audit.md). The higher singleton possibilities remain open, as do the other 3-adic supplier heights and the cases without this supplier structure.
