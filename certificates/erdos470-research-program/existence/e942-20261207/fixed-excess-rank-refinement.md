# The common divisor refines the four-smallest-mark bound

Let \(N\) be any odd abundant integer of rank \(r=\omega(N)\ge7\), put \(E=\sigma(N)-2N\) and \(h=(N,E)\), and fix a finite set of primes \(S\). Among the four smallest full primary powers there is a pair of marks \(p,q\) with
\[
 \left[\frac{L_pL_q}{(L_p,L_q)^2}\right]_{S^c}
   \gg_{S,\epsilon}(N/E)^{1/2}(Nh)^{-7/r}N^{-\epsilon},
 \qquad L_p=E+2N/p-\sigma(N/p).
\]
In particular, for fixed \(E\) and \(r\ge15\), the outside part in this reduced ratio is \(\gg_{E,S,\epsilon} N^{1/30-\epsilon}\). This includes every value of the common divisor. For \(E=N^{o(1)}\), the bound is \(N^{1/2-7/r-o(1)}\).

Write the ordered full primary powers as \(t_1\le\cdots\le t_r\). The [four-term estimate](deletion-orbit-valuation-audit.md) has denominator \((uv)^3\max(u,v)\) on a nondegenerate pair. Its valuation criterion makes a mark at which the exponents in \(N,E\) differ a good partner for every other mark.

If such a mark occurs among the first four, pair it with \(t_1\), using \(t_2\) if it is \(t_1\). The resulting denominator is at most \(t_1^3t_4^4\). Since \(N\ge t_1^3t_4^{r-3}\) and \(3-21/r\ge0\), this is at most \(N^{7/r}\).

If all four valuations agree, each of the four primary powers divides \(h\). The director's orbit theorem gives a nondegenerate pair \(u\le v\) among them. Then \(uv\mid h\), and \(N\ge u v^{r-3}\) because at least \(r-4\) other powers are at least \(v\). Consequently \(Nuv\ge u^2v^{r-2}\). As \(u\le v\) and \(3-14/r\ge0\), the required denominator \(u^3v^4\) is at most \((Nuv)^{7/r}\le(Nh)^{7/r}\). Substitution proves the bound. It is available together with the unrestricted \(N^{7/(r-2)}\) denominator from the original four-mark argument, so one can take the smaller of the two.

This addendum is the Existence lead's consequence of the director's four-mark argument and the exact pair-valuation audit. Independently checking it requires the two displayed order inequalities and the earlier four-term estimate.
