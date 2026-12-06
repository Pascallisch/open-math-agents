# A signed size bound with an optimized prime-power event count

Let \(N=A\prod_{i=1}^k p_i^{a_i}\) be odd, with \(k\ge1\) distinct fresh complete prime-power blocks and arbitrary unitary core \(A\). Put \(\Delta=\sigma(N)-2N\ne0\), \(B=12k+1\), and
\[
                         e_k=4^k-k2^k.
\]
Either some factor \(A\prod_{i\in S}p_i^{a_i}\) is perfect, in which case \(N\) is semiperfect, or
\[
                         N\le |\Delta|\,(BA)^{e_k}.
\]
In particular the bound holds for **every odd deficient** \(N\) and **every odd weird** \(N\) with this unitary decomposition, with no fixed divisibility conditions. It is linear in the absolute signed residual for fixed \(A,k\), and no exponent or prime-spread bound is assumed. Taking \(A=1\) gives an absolute bound at every fixed rank and residual. It does not bound the rank or exclude small fixed residuals at unrestricted rank.

This develops the [R168 stop marker](../hundredsixtyeighth/stop-marker-height.md), using the exact denominator after a block's height correction and a paired-event optimization. The condition excluding equality is different: it relies on positivity of the largest active prime in the numerator, or actual perfect-divisor detection when no block is active.

## The next event is bounded by its current exact-denominator envelope

Write \(I(X)=\sigma(X)/X\). Begin with \(I(A)\). For each fresh block insert a saturation event at height \(p\) (multiply by \(p/(p-1)\)) and a correction event at height \(p^{a+1}\) (multiply by \(1-p^{-a-1}\)). The index after all events is \(I(N)\). Insert a marker at real height \(Y=N/|\Delta|\), representing the additive final correction \(-\Delta/N\). Sort by height and stop upon reaching the marker. Assume \(Y>1\), since otherwise the claim is immediate. One may take the marker first in a tie.

A block is active from its saturation to its correction. Let \(J\) be the index before the next event and put
\[
        D=A\prod_{\rm active}(p_i-1)\prod_{\rm completed}p_i^{a_i}.
\]
The denominator of \(J\) divides \(D\). If a block is active, take the greatest active prime \(p\): no active denominator \(p_i-1\) can be divisible by \(p\), and the prime is fresh to both the core and all completed blocks. Therefore \(p\) divides the reduced numerator of \(J\) and \(J\ne2\). If no block is active, \(J\) is the index of the corresponding actual unitary divisor. Equality to two is the stated exception. A perfect divisor supplies a proper-divisor representation of every multiple by scaling, so the exception cannot occur when \(N\) is weird. It is also impossible when \(N\) is deficient, by monotonicity of abundancy under divisibility.

Consequently \(|J-2|\ge1/D\). Also every partial index is at most the fully saturated index, which is at most \((3/2)I(N)\le9/2\). Indeed all odd fresh primes are distinct integers \(\ge3\), every \(a\ge1\), and \(\prod_{n=3}^\infty(1-n^{-2})^{-1}=3/2\). If \(X\) is the next event height, including a next marker, the total absolute size of all remaining multiplicative index changes and the additive marker is at most
\[
 \frac{(27/4)k+(9/2)k+1}{X}\le B/X.
\]
For the saturation use \(1/(p-1)\le(3/2)/p\), and for the correction use its reciprocal event height. The final corrected value is exactly two, so \(X\le BD\). This proves the desired local inequality at each step and at the marker itself.

## Save the cost of matching each correction to its own prime

Set \(U=\log(BD)\). A saturation chooses \(x=\log(p-1)\ge0\) with \(x\le U\), and sends \(U\) to \(U+x\). Its correction replaces \(p-1\) in \(D\) by \(p^a\). Because \(p^{a+1}\le BD\), this sends \(U\) to at most \(2U-2x\). The datum \(x\) is retained only while that block is active.

For the purpose of an upper bound let every correction take the value \(2U-2x\) and permit arbitrary nonnegative real activation choices \(x\le U\). This only relaxes the admissible schedules: any original sequence remains feasible with its original activation choices because the transitions are monotone in \(U\). In the relaxed sequence \(U\ge2x\) for each active \(x\), since that holds at activation and every step is nondecreasing. Complete all missing events virtually after the marker. Their inclusion can only increase \(U\), so it suffices to bound the final \(U\) of any complete relaxed schedule.

Move all activations before all corrections. To justify the exchange, suppose the correction of \(x\) is immediately followed by activating \(y\), starting from value \(U\). The pair ends at \(2U-2x+y\), with \(0\le y\le2U-2x\). Reverse the pair, taking \(y'=\min(y,U)\), a feasible early activation. If \(y\le U\), the reversed end value is \(2U-2x+2y\), at least the old one. If \(y>U\), the new end value is \(4U-2x\), at least \(4U-4x\), which bounds the old one. The new active value \(y'\) is no larger than \(y\), so its eventual correction can only be less costly. All later transitions are monotone in current \(U\), and an activation feasible before remains feasible. The exchange therefore cannot decrease the final value.

For any chosen order of the final \(k\) corrections, the final value after all activations is
\[
 2^k U_0+\sum_i (2^k-2\,2^{k-j_i})x_i,
\]
where \(j_i\in\{1,\ldots,k\}\) is the position of the correction of block \(i\). All coefficients are nonnegative. Therefore every activation can take its largest feasible value, yielding \(x_i=2^{i-1}U_0\) in activation order. Among the corrections the best order is nondecreasing \(x_i\), because earlier coefficients of the subtracted costs \(2\,2^{k-j_i}\) are larger. With \(U_0=\log(BA)\), the maximal final value is
\[
       4^k U_0-\sum_{i=1}^k 2\,2^{k-i}2^{i-1}U_0
                 =(4^k-k2^k)U_0 .
\]
The marker satisfies \(\log Y\le U\) before it. This proves the signed size bound.

## Consequence for a fixed number of large unfitted blocks

In the [R301 first failed fold](../threehundredfirst/dense-shell-from-deficit-six.md), write \(M\) for the folded prefix, \(p\) for the first unfitted prime, and \(k\) for the number of remaining complete blocks. For any fixed \(k\) in this setting, the first-failure bounds of [R302](../threehundredsecond/first-escape-signed-pair.md) give \(\log M\le(1+o(1))\log p\), because \(M\ll p g\log q_0\) and \(p\) is exponentially larger than the shell's polynomial fringe. The present theorem applied with core \(M\) gives \(\log H\le(e_k+o(1))\log p\). Also \(M\gg_k p\): the exact prefix deficit is a positive integer and bounded above by \(O(k M/p)+6/(H/M)\), since each remaining abundance factor is at most \((1-1/p)^{-1}\). It follows that the positive even exponents of the unfitted blocks have sum at most \(e_k-2\) for sufficiently large \(q_0\). In particular, if exactly three remain their exponent sum is at most 38. This is an explicit height reduction **without** assuming their bases are comparable. It does not itself resolve the three-block case or the arbitrarily growing outlier count.

Director adaptation and paired-event optimization extending the R168 argument. Team Nonexistence independently reproduced the scheduler optimization and the non-equality and index bounds. The [exact replay](check-signed-marker.py) independently checks finite schedules and literal divisor-sum controls; it does not replace the proof.
