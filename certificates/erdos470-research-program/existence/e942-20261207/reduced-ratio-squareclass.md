# A squareclass from the ratio of the two single-mark gaps

Consider actual optional-631 E942 inputs \(Q=uvT\) with \(u=317^e,\ v=631^f\), and put \(s=f\bmod 2\). Let \(A/B=k_{317}/k_{631}\) be the positive ratio of the raw single-mark gaps in lowest terms. Let \(R=\operatorname{sf}(AB)\), \(D_0=\operatorname{sf}(N_1)\), and \(K=\operatorname{sf}(T)\), where \(\operatorname{sf}\) denotes the positive squarefree part. For fixed \(R\) the reciprocal sum of all possible distinct \(K\) converges, even if both single-gap squareclasses and the double gap vary.

More quantitatively, at a prescribed \(R\), the number of possible \(K\le Y\) is
\[
 \ll Y\min\{1,(\log(3R)/\log(2Y))^{7/4}\}.
\]
If \(D_0\) is prescribed as well, replace \(R\) by \(RD_0\) and the exponent by \(15/8\), except at the two pairs \((R,D_0)=(2,157),(158,12403)\). At these pairs the two particular fields coincide and the first estimate still applies. No actual E942 occurrence of either pair is known. The contents of \(T\), beyond its prescribed roughness, are unrestricted.

## What every output prime sees

Set \(p=317, q=631, D=(p-1)(q-1)\). For every odd prime \(\ell\mid\sigma(T)\) except 79, the original equation makes \(b=105\), \(u,v,T\), and \(D\) units modulo \(\ell\). Indeed \((Q,\sigma(Q))=1\), \((105,\sigma(Q))=1\), and the only other odd prime of \(D\) is 79. Reducing the single-gap definitions gives
\[
  k_p\equiv-b(p-1)vT,\qquad k_q\equiv-b(q-1)uT\pmod\ell.
\]
Both are units. Their product is \(b^2DT^2uv\) modulo \(\ell\). Removing the square common factor of the gaps and multiplying by \(Dq^s\) makes the result a nonzero square, because \(u\) and \(vq^s\) are squares. Thus \(\ell\) is split and unramified in the field of squareclass
\[
                         D_R=Dq^s R .
\]
This squareclass has odd 5-valuation. Raw gaps are units at 3,5,7 by reduction of their definitions modulo 105. They are also units at 157, since \(uk_p=a\sigma(vT)+157(p-1)\) and the analogous formula holds for \(vk_q\), while \(a\sigma(Q)=105Q+157\) is a unit at 157. The 3-valuation of \(D_R\) is even. There are at most two ratio fields for each \(R\), one for each parity of \(f\).

Duet's normalized two-mark identity gives the second output field with squareclass \(D_d=(157D/8)q^s N_1\), as in the [earlier squareclass theorem](gap-squareclass-kernels.md). Its 5-valuation is odd and its 3-valuation even. The two fields coincide exactly when \(R=\operatorname{sf}(2\cdot157N_1)\), since \((157D/8)/D\) has squareclass \(2\cdot157\).

The ordered joint-gap identity \((q-1)k_pF=8N_1 v(qv-1)+157pD\) and its reverse show that any common prime divisor of \(AB\) and \(N_1\) divides \(157Dpq\). The double gap is prime to \(2\cdot105pq\), and the single gaps are units at 157. Thus 79 is the only possible common prime. Field equality now forces every prime of \(D_0\) outside 79 and 157 to be absent, and forces 157 to divide \(D_0\) since \(157\nmid R\). This gives precisely \((2,157)\) and \((2\cdot79,79\cdot157)\). Conversely each pair has identical fields as a squareclass calculation. The first possible gap \(N_1=17\) always gives two independent fields.

## Transfer to the parity kernel of the same cofactor

For any prime \(t\mid K\), its true odd height gives \(t+1\mid\sigma(T)\), even if \(t\mid T/K\). Every odd factor of \(t+1\) except 79 must split for the nontrivial fixed field \(D_R\). The ordinary upper-bound sieve consequently bounds the possible primes \(t\le X\) by \(O_R(X/(\log X)^{3/2})\). Partial summation gives a convergent reciprocal sum of these primes. The product of \((1+1/t)\) converges and majorizes the reciprocal sum of the distinct squarefree products \(K\). Sum over the two parities. [Original one-character sieve in R107](../../hundredseventh/thin-cyclotomic-inputs.md)

For the uniform version write \(K=mt\). R373's output norm gives the additional split character of squareclass \(16485q^s m\) for the same primes dividing \(t+1\), with the documented omissions. It has odd 3-valuation, so it is independent of either one fixed ratio field or both fixed fields when the latter are distinct. The conductor of the fixed field is \(O(R)\), and those of the two fixed fields and their product are \(O(RD_0)\). Adding the third character multiplies the corresponding upper bound by \(O(m)\). These are exactly the independence, cutoff and bounded-local-degree hypotheses in the existing uniform sieve proof. With one fixed sign its parameters are \(\alpha=1/2,\beta=1/4\). With two fixed signs they are \(\alpha=3/4,\beta=1/8\). The exponent \(1+\alpha+\beta\) gives the two displayed claims. This transfer counts potential kernels and supplies no bound on the square part of \(T\). [Full dyadic and character estimates](gap-squareclass-kernels.md) · [Uniform one-sided harmonic estimate and earlier sieve proof](../ultra-20261206/e942-moving-kernels.md)

The [outside-part theorem](moving-single-gap-ratio.md) forces growing primes with unequal gap valuations. The present result applies when all these moving differences are even so that \(R\) stays fixed. The proof uses \(e\) even to remove the 317 squareclass, a property of the actual E942 equation. With general marked powers one would retain both parity factors. The even control 70 satisfies that adjusted output congruence, although its small cofactor supplies no unramified test prime. The companion script checks the general congruence on true induced equations with unramified output primes and the two symbolic field coincidences. [Source](reduced-ratio-squareclass.py) · [Receipt](reduced-ratio-squareclass.out)

The Existence lead supplied the ratio field, its joint ramification restrictions, the two exceptional squareclass pairs and the transfer. The norm character is the director's R373 specialization and the second field uses Duet's double gap. The uniform sieve estimates are inherited from the earlier Existence proof. Independent review is pending.
