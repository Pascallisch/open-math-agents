# A forbidden middle range for prime support, and a three-halves excess bound

The dense-shell interval can be aimed at the **actual** excess without folding the tail at all. If a sufficiently populous shell is neither too small nor too large relative to \(E\), its proper center by itself represents \(E\). This puts a restriction on the prime support of every odd weird number with large excess, not only on numbers with polynomial prime spread.

## A local form of the quadratic-template lemma

There is an absolute constant such that, for any sufficiently large \(x\), a shell \([x,2x)\) containing \(n\ge x/(\log x)^2\) distinct prime bases of a number has the following property. Let \(P_0\) be the product of their full actual powers and \(s_0=\sigma(P_0)-P_0\). The sums of distinct proper divisors of \(P_0\) contain \([g,s_0-g]\) with
\[
 g\ll x^3(\log x)^3\log\log x,
 \qquad s_0\ge P_0n/(2x).
\]
Indeed the [quadratic-template construction](../twohundredfortieth/quadratic-templates-cubic-fringe.md) uses only local information. Put \(D=2+x/n\). Weighted repeated gaps give a template of normalized span \(L\) with \(dL\gg n/\log D\) and \(L\gg n^2/(x\log D)\). In an anchor bin of length \(L\), at least \(\gg nL/x\) unused primes occur. When \(n\ge x/(\log x)^2\), this number is at least \(x\) divided by a fixed power of \(\log x\). Brun–Titchmarsh at modulus one then gives endpoint separation \(\delta\gg (nL/x)\log x\). Thus \(d\delta\gg n^2\log x/(x\log D)\). Use the same disjoint scaled-template construction until reaching width \(10x^2\), and repair the step \(d\) residues. The total seed mass is
\[
 O\bigl(x^3+x^4/(d\delta_{\min})\bigr)
 =O\bigl(x^3+x^5\log D/(n^2\log x)\bigr)
 =O\bigl(x^3(\log x)^3\log\log x\bigr).
\]
The number of anchor pairs remains polylogarithmic, so fresh disjoint choices exist. The degree-two ground set still reserves \(o(n^2)\) coins. The exact grade completion therefore works through all actual exponents, as before. No assumptions were made about primes outside this shell.

## A wide range in which the support must be sparse

Let \(N\) be odd weird with \(E=\sigma(N)-2N>0\). For large \(E\), put
\[
 L_E=C\log E\log\log E,
 \qquad U_E=\frac{cE^{1/3}}{\log E\,(\log\log E)^{1/3}},
\]
with a sufficiently large absolute \(C\) and sufficiently small absolute \(c>0\). Then **every** shell \([x,2x)\) whose left endpoint lies in \([L_E,U_E]\) contains fewer than \(x/(\log x)^2\) distinct prime factors of \(N\).

If such a shell had enough primes, the local theorem gives \(g\le E\) by the upper bound on \(x\). On the other hand \(P_0\ge x^n\) and \(n\ge x/(\log x)^2\) give \(\log P_0\ge x/\log x\). At \(x\ge L_E\) this exceeds \(2\log E\) for sufficiently large \(C\) and \(E\); moreover \(s_0\ge P_0/(2(\log x)^2)\). Thus \(s_0-g>E\) for large \(E\). All terms in the attained representation of \(E\) would be proper divisors of \(P_0\), hence proper divisors of \(N\), contradicting weirdness. Neither a first-crossing hypothesis nor any previous fit of a prime jump is needed.

Cover \([L_E,U_E]\) by successive dyadic shells starting at \(L_E\), stopping with the shell whose left endpoint is at most \(U_E\). The last shell may extend past \(U_E\); it still has an allowed left endpoint. The reciprocal mass of prime factors of \(N\) in the band obeys
\[
 \sum_{\substack{r\mid N\;\text{prime}\\ L_E\le r\le U_E}}\frac1r
 \ll\sum_{j\ge0}\frac1{(\log L_E+j\log2)^2}
 =O(1/\log\log E).
\]
This concerns distinct bases, but the logarithmic contribution to the abundancy index of all powers in the band is still \(O(1/\log\log E)\), by comparison with the saturated Euler factors \((1-1/r)^{-1}\).

Even without the short-interval prime-count input, integer spacing in the anchor bins gives \(g\ll x^3(\log x)^4\log\log x\). The argument then uses the slightly smaller right endpoint \(cE^{1/3}/((\log E)^{4/3}(\log\log E)^{1/3})\), and the same reciprocal-mass bound. Either endpoint has logarithm \((1/3+o(1))\log E\), so the leading exponent below is unchanged. Its only global distribution input is prime Mertens.

## Consequence for the greatest prime and improved exponent

Let \(A_E\) be the divisor of \(N\) consisting of all full powers of primes below \(L_E\), taking \(A_E=1\) if there are none, and let \(q_*\) be the largest prime factor of \(N\). The contribution of primes above \(U_E\) is bounded by the full prime reciprocal sum, plus \(O(1/U_E)\) from squared reciprocals. Prime Mertens therefore gives the uniform necessary inequality
\[
 \log(2/I(A_E))
 \le \log\!\left(\frac{\log\max(q_*,U_E)}{\log U_E}\right)
      +O(1/\log\log E).
\]
It follows by taking logarithms in \(I(N)>2\); if \(q_*\le U_E\) the logarithmic term on the right is zero. Thus if the small-prime part stays bounded away from abundance, the greatest prime has to be large relative to \(E\). In particular if there is no small-prime part, \(q_*\ge E^{2/3-o(1)}\), or \(E\le q_*^{3/2+o(1)}\), **without** a bounded prime spread hypothesis in this conditional formulation.

For the established bounded-spread problem, let \(N=HP\) with fixed deficient \(H\), \((H,P)=1\), exterior range \([p,q_*]\) with \(q_*\le p^B\) for fixed \(B\), and \(N/q_*\) deficient. The [cubic fringe bound](../twohundredfortieth/quadratic-templates-cubic-fringe.md) gives \(\log E=O_{H,B}(\log p)\) for any weird candidate. Hence along any subfamily with \(E\to\infty\), all exterior primes exceed \(L_E\) for large \(p\), while the prime factors of the fixed \(H\) are below \(L_E\). Thus \(A_E=H\); for large \(p\) the largest exterior prime is also the largest prime of \(N\). Since \(\log U_E=(1/3+o(1))\log E\), the inequality yields
\[
 E\le q_*^{(3/2)I(H)+o(1)}\qquad(p\to\infty).
\]
Bounded \(E\) cases already satisfy this upper bound. For a hypothetical least odd weird number with polynomial prime spread and large least prime, use \(H=1\) and deficiency of \(N/q_*\) to get the exponent \(3/2+o(1)\) in the greatest prime, in place of cubic up to logarithms. This is a necessary size restriction on its excess, not an existence or nonexistence result.

As a consequence, in that same fixed-\(H,B\) limit the number of exterior prime factors of \(\gcd(P,E)\), counted with multiplicity, is at most \(\lfloor 3BI(H)/2\rfloor\) eventually. Each such prime is at least \(p\), and the displayed excess bound is \(p^{3BI(H)/2+o(1)}\), so an integer count cannot exceed the floor for large \(p\). The bound gives no positive lower limit on suppliers.

The method does not require internal supplier edges. What remains open is small excess that never reaches a proper center, or abundant support concentrated in a small-prime component whose index is already arbitrarily close to two. Director's proof, independently reviewed by the first-abundance specialist.
