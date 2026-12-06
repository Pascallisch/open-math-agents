# A uniform abundance obstruction for large odd divisor-sum primes

Let \(N\) be an odd positive integer and let \(\mathcal L\) be the set of distinct odd prime divisors of \(\sigma(N)\), with \(k=|\mathcal L|\ge1\). Fix \(d\ge1\), and let \(M\) be the smallest even integer at least \((12d+1)k\).

**Theorem.** If every \(\ell\in\mathcal L\) is at least \(M^{2d}\), and every even exponent in the prime factorization of \(N\) is at most \(2d\), then \(N\) is deficient. The result assumes no bound on the number of input primes, on the odd exponents, or on the size of \(N\). In particular, if such an output support occurs for an odd weird \(N\), some even exponent exceeds \(2d\).

## The pointwise bound

For an input prime power \(p^e\), write \(I(p^e)=\sigma(p^e)/p^e\). We always have \(\log I(p^e)<1/(p-1)\). For Mersenne input primes, include the unlimited-exponent envelope at the first four, \(3,7,31,127\); every other Mersenne prime has an odd length \(j\ge11\). Thus the baseline finite product \(C=\prod_{p=3,7,31,127}p/(p-1)\) and additional log tail
\[
 R=\frac{4}{3(2^{11}-2)}
\]
cover all Mersennes, even if a block is counted again below. The tail uses \(2^{11+2t}-2\ge 4^t(2^{11}-2)\).

For an **odd** exponent, \(p+1\mid\sigma(p^e)\). Hence for a non-Mersenne base we can write \(p+1=2^a v\) with \(a\ge1\), and \(v=\prod_{\ell\in\mathcal L}\ell^{t_\ell}>1\). For this whole class, any least output bound \(B\le\min\mathcal L\), with \(B>1\), gives the log bound
\[
 U_{\rm odd}
 \le \frac{B}{B-1}\left(\prod_{\ell\in\mathcal L}(1-\ell^{-1})^{-1}-1\right).
\]
Indeed \(1/(p-1)=1/(2^a v-2)\le [B/(B-1)]/(2^a v)\), and \(\sum_{a\ge1}2^{-a}=1\). Each \((a,v)\) determines at most one base. This bound does not assume odd input powers are singletons.

For a fixed **even** exponent \(e=2j\), \(\sigma(p^e)\) is odd and is exactly one of the nontrivial monomials \(v\) in these outputs. A given monomial gives at most one base for that \(e\) by strict monotonicity. Choose even integers \(m_{\ell,j}\ge2\) with \(m_{\ell,j}^{2j}\le\ell\). The binomial comparison \(v=\sigma(p^{2j})<(p+1)^{2j}\) implies
\[
 p+1>\prod_{\ell\in\mathcal L}m_{\ell,j}^{t_\ell}.
\]
The right side and \(p+1\) are both even integers. Thus \(p-1\ge\prod m_{\ell,j}^{t_\ell}\), yielding the log bound
\[
 U_{2j}\le\prod_{\ell\in\mathcal L}(1-m_{\ell,j}^{-1})^{-1}-1 .
\]
The weighted product is useful for specific unequal outputs. It remains an upper bound if some monomials are excluded by another theorem and their terms are removed.

## Uniform estimate and consequences

Under the theorem's hypothesis use \(B=M^{2d}\), \(m_{\ell,j}=M\). By Bernoulli's inequality,
\[
 (1-1/M)^{-k}-1\le \frac{k}{M-k}.
\]
The sum over all \(j\le d\) is at most \(1/12\). Since \(B\ge169 k^2\), the odd non-Mersenne contribution is at most \(169/168^2\), using \(k/(B-k)\le1/168\). Thus
\[
 I(N)\le C\exp\!\left(R+\frac1{12}+\frac{169}{168^2}\right)<2 .
\]
The last comparison is exact, for example by \(\exp(t)\le1+t+t^2/[2(1-t/3)]\), \(0\le t<3\). The rational upper endpoint is below 1.994283. The nonexistence lead independently checked the argument and arithmetic.

For \(k=2,d=1\), this implies that two odd output primes both at least \(26^2=676\) force an even input exponent at least four. For the concrete two-output case \(d=2\), use \(m_{\ell,2}=m\) and \(m_{\ell,1}=m^2\) when both outputs are at least \(m^4\), \(m\) even. One can omit every square monomial at these two lengths, except the length-five prime input 3 giving 121. This follows from consecutive-square bounds \(p^2<1+p+p^2<(p+1)^2\), and
\[
 \left(p^2+\frac{p-1}{2}\right)^2<1+p+\cdots+p^4<
 \left(p^2+\frac{p+1}{2}\right)^2\quad(p\ge5\text{ odd}).
\]
The exception is excluded at the bounds below. Define \(F(z)=(1-z)^{-2}-(1-z^2)^{-2}\). The combined log tail is bounded by
\[
 R+\frac{B}{B-1}\left((B/(B-1))^2-1\right)+F(1/m)+F(1/m^2),
 \qquad B=m^4 .
\]
The following exact inequalities give additional thresholds. They eliminate abundance if all even exponents are at most four.

| Hypotheses on the two odd outputs or on \(N\) | Minimum of both odd outputs at least |
|---|---:|
| No additional hypothesis | \(24^4=331776\) |
| \(3\nmid N\) | \(6^4=1296\) |
| \(\gcd(\ell_1-1,\ell_2-1)\) is a power of 2 | \(12^4=20736\) |

For the middle row the Mersenne baseline product omits 3. For the last row, Bang–Zsigmondy restricts odd-exponent lengths to \(2,4,8,2q\) with odd prime \(q\). Length \(2q\) would consume both outputs as distinct primitive primes of orders \(q,2q\), contradicting the gcd hypothesis. Length 4 or 8 at any of the first four Mersenne inputs is excluded by the small odd factor of \((p^2+1)/2\), respectively \(5,5,13,5\). Consequently only their singleton factors are needed; all later Mersenne powers remain covered by the full tail. The exact rational inequalities are recorded in [the replay](check-large-output-envelope.py).

This restricts the largest even exponent when the prime support of \(\sigma(N)\) is large. It does not constrain small-output support in general or resolve Erdős 470(i). Proof by the director, with the uniform case independently audited by Team Nonexistence. Dot's external review is outstanding.
