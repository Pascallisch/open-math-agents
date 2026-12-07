# Audit of Dot's odd-spacing step and a discrete scale for the actual excess

Use the [fixed-rank height theorem](small-excess-heights.md) with distinct odd bases \(p_i\sim rS\), integer \(S\to\infty\), and fixed \(r\ge3\). Write \(\mu=\sum p_i/r\), \(h=r(r-1)\), \(T=\prod p_i^{v_i}\), \(P=\prod p_i,\ L=\prod(p_i-1)\). The [referee return](../../actual-excess-directive/evidence/dot-ab984e3a3541-20261207T071729Z-dot-ae-height-result.md) is Dot's. Dot independently audited the original recurrence and introduced the consecutive-integer comparison that extends the first-height threshold. Nonexistence I, an author of the original height argument, independently checked the asymptotic transfer below; this is a disclosed overlap with the underlying construction.

**Consequence.** Whenever every height is at least \(r\) and the true \(e=E/D\) is positive,
\[
                     \liminf e/\mu^h\ge1 .
\]
On every such sequence with bounded \(e/\mu^h\), all heights equal \(r\) eventually and the distance of \(e/\mu^h\) from the positive integers tends to zero. This quantizes a bounded normalized excess on a fixed exponent scale. The remaining suffix-height recurrence retains its own assumptions.

Indeed the same exact positive integer from the original note satisfies
\[
 A=SP-(S+1)L=\eta+n_r/r+o(1),\qquad \eta=eL/T,\quad n_r=\#\{i:v_i=r\}.
\]
The \(o(1)\) in the bracket contribution is uniform in all heights at least \(r\); only the \(n_r\) smallest-height summands can contribute a nonzero limit. If \(n_r<r\), at least one additional base factor gives \(T/L\gg_r\mu^{h+1}\). On any subsequence with \(e/\mu^h\) bounded, the right side would be \(n_r/r+o(1)\), contradicting positive integrality. Thus all heights are \(r\), \(T/L\sim\mu^h\), and \(\eta=A-1+o(1)\).

For completeness the value \(A=1\) is impossible along an infinite all-height-\(r\) subsequence, regardless of the upper bound on \(e\). Put \(V=\sum ((p_i-\mu)/\mu)^2\). In the source expansion, \(A=1\) gives
\[
 rS/\mu=1-V/r-(r+1)/(2\mu)+o(V+1/\mu).
\]
The products of distinct height-loss factors contribute \(O_r(\mu^{-r-1})\) after scaling by \(SP\). The expansions of \(P/\mu^r\) and \(\mu^{r+1}\sum p_i^{-r-1}\) thus give, with \(\eta\) retained exactly,
\[
 0=\eta-(r+1)/(2\mu)+(r+2)V/2+o(V+1/\mu).
\]
Their Taylor remainders are uniform because \(\max |p_i/\mu-1|=o(1)\) and the quadratic terms sum to \(V\). Positivity of \(\eta,V\) first implies \(\eta,V=O(1/\mu)\). It then implies \(\limsup\mu V\le(r+1)/(r+2)<1\). The preceding expansion gives \(\mu V=\sum p_i-r^2S-\binom{r+1}{2}+o(1)\). The integer on its right is eventually zero, so \(\mu=rS+(r+1)/2\) exactly.

The \(r\) consecutive integers centered at this mean have index product \(\prod y/(y-1)=(rS+r)/(rS)=1+1/S\) and variance sum \(\Delta_0=r(r^2-1)/12\). Distinct odd bases have variance sum \(\Delta\ge4\Delta_0\), by the exact pairwise difference identity. The second derivative of \(f(x)=\log(x/(x-1))\) is \((2x-1)/(x^2(x-1)^2)=(2+o(1))/\mu^3\) uniformly between all the bases, reference arguments and their common mean. The difference of the two logarithmic product sums is at least
\[
 \big[(1-o(1))\Delta-(1+o(1))\Delta_0\big]/\mu^3 \gg_r \mu^{-3}.
\]
This remains true when the unnormalized variance is unbounded. Exponentiating and multiplying by \(SL\) now give \(A\gg_r\mu^{r-2}\), contradicting \(A=1\) since \(r\ge3\). Therefore every bounded-subsequence limit of \(e/\mu^h\) is a positive integer, proving the claims.

The limiting integer has a prescribed parity along any constant-parity subsequence of \(S\). Indeed \(A\equiv SP\equiv S\bmod2\) because every exterior prime is odd. Thus finite limits \(m\) satisfy \(m\equiv S-1\bmod2\). For an odd normalized core \(D\mid K\), \(S=2K/D-1\) is odd. Its bounded-scale limits are positive even integers and the unconditional lower bound strengthens to \(\liminf e/\mu^h\ge2\).
