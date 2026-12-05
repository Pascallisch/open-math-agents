# First blocked divisor cut, with exact actual-excess margin

This complements Team Nonexistence's [sorted-block theorem](sorted-row-prefix.md). The block method keeps natural scaled rows intact and may avoid a poorly chosen degree sequence. Splitting down to individual divisor coins is optimal for the *fixed-interval extension rule*. This does not mean optimal for the true subset-sum problem.

Let \(N\) be abundant with \(E=\sigma(N)-2N\). Suppose any seed set \(\mathcal S\) of distinct proper divisors certifies \([A,T-A]\) with \(T=\sum\mathcal S\), and \(A\le E\). For each unused proper divisor \(d\) set
\[
 U_d=\sum_{u\mid N,\ u<d}u+\sum_{t\in\mathcal S,\ t\ge d}t.
\]
If the smaller unused divisors have joined, the current interval just before \(d\) is exactly the guaranteed interval \([A,U_d-A]\), where "guaranteed" does not claim larger intervals or other sums are absent. A single coin \(d\) fits whenever \(d\le U_d-2A+1\). If the process stops at its first failed coin and cannot represent \(E\) inside its tracked interval, then
\[
 U_d\le\min(d+2A-2,E+A-1).
\]
For \(d\) above all seed coins this is a pure truncated-divisor-sum inequality. If all coins fit, the upper endpoint is \(\sigma(N)-N-A=N+E-A\), so it covers \(E\) since \(A\le E\) and \(A<N\) for the usual deficient-core seed.

These statements are exact about the tracked interval. The derivation first walks unused divisors in increasing order, adding the preceding ones exactly once; subtracting the consumed seed coins from the complement yields \(U_d\). If the first unfittable coin cannot join, no larger unused coin fits the current width. For a block whose maximum internal subset-sum gap fits the width, its members can also be added one at a time in increasing order. Indeed its gap is \(\max_i(c_i-\sum_{j<i}c_j)\), by the greedy deficit lemma. Thus a successful block schedule can be unpacked into a single-coin schedule. If any such schedule succeeds in adding every coin, the sorted single-coin rule succeeds as well: using a cheaper currently available coin cannot reduce the width or disable a later arbitrary ordering. Conversely, a failed cut does not exclude non-greedy use of holes in the seed fringe, nor prove that the true excess is unattainable.

## Actual resolved separation

The calculation at \(N=15(7)(11)(383)=442365\) demonstrates why the cut should use cumulative mass. The earlier adjacent-prime requirement for \(C=15\) was a ratio at most \(11/3\); the real jump is \(383/11\). The seed \(V=\{7,11\}\) nevertheless supplies \([3,24]\). The scaled row at 383 has cost 766 but the preceding smaller rows provide width 1144. The true excess is 6, and the final center is \([3,442368]\). Removing the largest of the five primes leaves deficient 1155, and removing any other leaves smaller abundancy index, making 442365 strictly primitive abundant. This is a fully semiperfect control.

The same proof supplies a nontrivial arbitrary-exponent comparison family. For every fresh odd prime \(q\) and exponent \(a\ge1\), an abundant \(1155q^a\) is semiperfect. In fact \(\sigma(1155)=2304\), so saturation requires \(q<385\). Every fresh odd prime \(q<385\) is at most 383, and its singleton excess is \(2304-6q\ge6\), which cannot decrease at higher exponent. The old full center on the **proper** 1155 divisors is \([3,1146]\), maximum proper subset gap 2. Adding bare \(q\) fits the width and enlarges it to \(1144+q\ge3q\). Apply the completed seeded fold with core 1155, one exterior base, gap 2 and reciprocal test \(1148/q\ge2\). The resulting full center covers the actual excess at unrestricted height. The [replay](primitive-payout-control.py) verifies the two exact old quantities and all inequalities. This work is independent of the larger finite candidate searches.

Next objective. With the available upper bounds on relative excess, show that any strictly primitive abundant support has a seed for which no simultaneous cut inequality can intervene before true excess. Conversely, look for genuinely semiperfect primitive controls that realize such a cut for all useful small seeds. Exact cut failure alone is not an odd-weird certificate.
