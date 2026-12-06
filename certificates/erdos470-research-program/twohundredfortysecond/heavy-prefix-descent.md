# Descent for a bulky prime prefix at the actual excess

The [forbidden middle band](../twohundredfortyfirst/excess-forbidden-middle.md) controls prime factors above about \(\log E\log\log E\), where \(E=\sigma(N)-2N\). Here a **large divisor supported below a cutoff** lets an interval from a much smaller shell grow through that divisor's factors without addressing any prime above the cutoff. This gives a separate restriction on nearly abundant small-prime parts.

## The one-step descent

Let \(N\) be odd weird and let its excess \(E\) be sufficiently large. Let \(U_E=cE^{1/3}/(\log E(\log\log E)^{1/3})\) be the right endpoint in the forbidden-band theorem, with \(c\) as small as needed there. For real \(T\), write \(A(T)\) for the product of the full powers in \(N\) at prime bases **strictly below** \(T\), and set
\[
 J(T)=C\log T\log\log T
\]
with a sufficiently large absolute constant \(C\). For all sufficiently large \(T\le 2U_E\), if
\[
 A(T)\ \ge\ 8E(\log T)^2,
\]
then every shell \([x,2x)\) with \(J(T)\le x\le T/2\) has fewer than \(x/(\log x)^2\) prime bases of \(N\). In particular,
\[
 \log I(A(T))-\log I(A(J(T)))\ll\frac1{\log\log T},
 \qquad I(t)=\sigma(t)/t.
\]
There is no bounded-spread assumption, no limitation on the exponents, and no restriction on the prime factors above \(T\).

To prove this, suppose such a shell has \(n\ge x/\log^2x\) bases. Let \(P_0\mid A(T)\) contain their full powers, and put \(s_0=\sigma(P_0)-P_0\). The local quadratic-template theorem gives a proper-divisor center \([g,s_0-g]\) with \(g=O(x^3(\log x)^3\log\log x)\), \(g\ge1\), and \(s_0\ge P_0n/(2x)\). The condition \(x\le U_E\) makes \(g\le E\). Also \(\log P_0\ge n\log x\ge x/\log x\), so \(x\ge J(T)\) implies \(P_0\ge T^{10}\) for sufficiently large \(C,T\). In particular \(s_0-2g\ge Tg\) and \(s_0-g\ge P_0/(4\log^2 T)\). All other bases of \(A(T)\) are less than \(T\) and coprime to \(P_0\), so the exact [optional prime-power fold](../twohundredthirtyfifth/thinned-progression-crossings.md) gives an interval at least
\[
 [g,\ \sigma(A(T)/P_0)(s_0-g)]
\]
of sums of distinct proper divisors of \(N\). Indeed each coin retains a proper \(P_0\) part. The upper endpoint is at least \(A(T)/(4\log^2 T)\ge2E\). The interval thus hits \(E\), contradicting weirdness.

For the index bound, cover \([J(T),T/2)\) by successive shells starting at \(J(T)\) with left endpoint at most \(T/2\); use the extra shell \([T/2,T)\) if needed. Each shell stays below \(T\) and its reciprocal contribution is \(O(1/\log^2 x)\). Summing gives \(O(1/\log J(T))=O(1/\log\log T)\). All actual powers contribute at most twice this reciprocal mass to the logarithm of the index. The conventions on strict cutoffs and half-open shells avoid endpoint losses.

## Iteration under a large prime-power anchor

Suppose \(q^a\parallel N\), \(q<T_0\le2U_E\), and \(q^a\ge8E(\log T_0)^2\). Starting from \(T_0\), replace \(T\) by \(J(T)\) as long as the current \(T>q\) is sufficiently large. While the anchor is in the prefix, the prefix size condition holds automatically. Stop at the first target threshold \(T_{j+1}\le q\), when \(q\) is beyond the absolute lower threshold. The logarithmic losses add to \(O(1/\log\log q)\): for all sufficiently large \(T\), \(\log\log J(T)\le \tfrac12\log\log T\), so the sum of inverse values is bounded by a geometric multiple of the last one used. In particular the log-index contribution of primes in \([q,T_0)\) is \(O(1/\log\log q)\). The anchor is **not** used at a cutoff at or below its own base.

If the least prime \(p\) tends to infinity and its exact power satisfies \(p^{v_p(N)}\ge8E(\log U_E)^2\) when \(p<U_E\), descend from \(T_0=U_E\) through \(p\). The final prefix is one, so the log index below \(U_E\) is \(o(1)\); if \(p\ge U_E\) it is already zero. Abundance and the prime Mertens bound above \(U_E\) give
\[
 q_{\max}\ge E^{2/3-o(1)},\qquad E\le q_{\max}^{3/2+o(1)}
\]
as \(E,p\to\infty\). This transfers the three-halves exponent to this large-power regime **without** a polynomial spread or deficient largest-prime direction hypothesis. A fixed old prefix below a growing anchor can instead be kept in the index inequality; it need not be regarded as having index one.

## A fixed-anchor compactness consequence

Suppose, along an infinite sequence of odd weird numbers with \(E\to\infty\), a fixed odd prime \(q_0\) has \(q_0^{v_{q_0}(N)}\ge8E(\log L_E)^2\), where \(L_E=C_0\log E\log\log E\) is the band start in R241. Assume also \(q_{\max}\le E^{1/3+o(1)}\). Then, on a diagonal subsequence, the full prime-power profiles at bounded primes converge to a generalized profile with **infinitely many distinct supported primes** and index exactly two. This is a restriction, not a contradiction.

The band and the full prime reciprocal sum above \(U_E\) show that the contribution from primes \(\ge L_E\) tends to zero in the log index. From the anchor size, \(I(N)-2=E/N\le1/(8\log^2 L_E)\to0\), so \(I(A(L_E))\to2\) even without primitivity. For any fixed sufficiently large \(K\) with \(J(K)>q_0\), descend from \(L_E\) to the first threshold at most \(K\); every step uses a prefix still containing the anchor. This gives uniformly
\[
 0\le\log I(A(L_E))-\log I(A(K))\ll1/\log\log K.
\]
By diagonal selection each prime's exponent becomes constant or tends to infinity on a single subsequence. At each fixed cutoff the index converges, using \(I(q^\infty)=q/(q-1)\), and the uniform tail bound gives total limiting index two. The anchor \(q_0\) is saturated. If the limiting support were finite, let \(r\) be the largest saturated base. It divides the numerator of the natural finite product expression and none of the denominators: finite exponents use other bases, and all saturated denominators are \(q-1<r\) or at most \(r-1\). Thus equality to two is impossible. The limiting support must be infinite. If the original sequence is strictly primitive abundant, every fixed finite divisor admitted by the limiting profile is strictly deficient, since it eventually divides each much larger \(N\) properly. An infinite limiting profile with index two is not ruled out by this argument.

## Small-or-smooth compression without an anchor

For a sequence of **strictly primitive abundant odd weird** numbers with \(E\to\infty\) and \(q_{\max}\le E^{1/3+o(1)}\), let \(K(E)\to\infty\) be any cutoff with \(K(E)\le L_E\). There is a proper deficient divisor \(D\mid N\) with \(I(D)=2-o(1)\) and at least one of
\[
 D<8E(\log L_E)^2,
 \qquad \text{all prime bases of }D\text{ are below }K(E).
\]
Indeed the greatest prime goes to infinity in a strictly primitive abundant sequence of unbounded size. Otherwise a subsequence has fixed finite prime alphabet, and its exponent vectors form a finite antichain by Dickson's lemma (a smaller abundant vector would be a proper abundant divisor of the larger). By the deficient greatest-prime direction, \(E/N<2/q_{\max}=o(1)\). The forbidden middle band and the reciprocal upper tail then give \(I(A(L_E))\to2\), even if that prefix equals \(N\).

Descend from \(L_E\) while \(T>K(E)\) and the current \(A(T)\) is bulky. If it first fails the size test, take that prefix, which satisfies the first displayed alternative. If a cutoff reaches \(K(E)\), it satisfies the second alternative. The cumulative log-index losses are \(O(1/\log\log K(E))=o(1)\), so the chosen prefix still has index tending to two. If this prefix happens to be all of \(N\), replace it by \(N/q_{\max}\); its size and prime cutoff can only decrease, and on removing one copy of the greatest prime the index changes by \(o(1)\). The chosen proper divisor is therefore deficient. This reduction does not bound the size of the very smooth alternative or exclude such near-abundant deficient divisors.

## Retained scope

If \(A(T)<8E(\log T)^2\), the local size hypothesis fails and no descent is claimed at that cutoff. The proof does not remove this case or settle small excess. Independently of the descent, for sufficiently large \(E\) every divisor that can occur in a representation of \(E\) uses at most three prime factors **with multiplicity** from above \(U_E\), since \(U_E^4>E\). That limits the high-tail choices, but does not supply a representation using them. The first-abundance specialist independently checked the one-step and anchor/descent limits. A [finite exact control](check-heavy-prefix.out) checks the prefix-only representation mechanism without using the asymptotic onset.
