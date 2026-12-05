# Joint exact-output budgets for arbitrary odd cyclotomic layers

Let \(U\) be an odd square with prime powers \(p^e\parallel U\), and write \(S=\sigma(U)\). For each input block, the labels \(d>1\) dividing \(e+1\) are odd and give distinct cyclotomic factors \(\Phi_d(p)\) in \(S\). These labels can track which actual output primes are available, rather than just quadratic signs or abundance bounds.

## Remove at most one exceptional output

Let \(d>1\) be odd, \(p\) an odd prime, and \(\ell\) a prime dividing \(\Phi_d(p)\). If \(\ell\nmid d\), then \(\operatorname{ord}_\ell(p)=d\) and \(\ell\equiv1\bmod d\). Indeed \(p\ne0\bmod\ell\), \(X^d-1\) is separable over the residue field, and an order properly dividing \(d\) would give a root in another cyclotomic factor.

If \(\ell\mid d\), write \(d=u\ell^h\) with \(\ell\nmid u\). The cyclotomic identity
\[
\Phi_{u\ell^h}(X)=\Phi_u(X^{\ell^h})/\Phi_u(X^{\ell^{h-1}})
\]
implies \(\Phi_{u\ell^h}(X)\equiv\Phi_u(X)^{\varphi(\ell^h)}\bmod\ell\). Thus \(u=\operatorname{ord}_\ell(p)\) and \(u\mid\ell-1\), so \(\ell\) must be the largest prime divisor of \(d\). Its valuation in this layer is exactly one: the ratio \((p^{u\ell^h}-1)/(p^{u\ell^{h-1}}-1)\) has valuation one by odd-prime lifting, and among its factors \(\Phi_{v\ell^h}(p)\), \(v\mid u\), only the \(v=u\) factor can contribute. This includes \(u=1\).

Put \(Q(p,d)=\Phi_d(p)\) with this possible exceptional factor removed once. Every prime dividing \(Q(p,d)\) is \(1\bmod d\), and
\[
Q(p,d)>\frac{(p-1)^{\varphi(d)}}{P(d)},
\]
where \(P(d)\) is the largest prime of \(d\). The inequality follows from \(|p-\zeta|>p-1\) at every primitive \(d\)-th root of unity. In particular \(Q(p,d)>1\) because \(\varphi(d)\ge P(d)-1\) and \(2^{P(d)-1}>P(d)\). The whole successor \(e+1\) must therefore divide \(\ell-1\) for at least one actual output prime of \(S\). This recovers the relevant primitive-divisor consequence directly and makes it explicit for a target divisor sum.

## Joint capacity, not independent residue tests

Select any distinct actual labels \((p,d)\), maybe from different blocks or different indices of one block. Their stripped output product divides the part of \(S\) supported on the **union** of the allowed prime progressions:
\[
 \prod_{(p,d)} Q(p,d)
 \ \mid\
 \prod_{\ell:\ \exists(p,d)\ \ell\equiv1\bmod d}
        \ell^{v_\ell(S)} .
\]
In particular the product of the displayed lower bounds cannot exceed this available amount. No output valuation can be counted twice when progressions overlap. For an exact precursor the actual \(S\) is the required \(J=(r-1+kr^a)/8064\), so this is an exact necessary test against the factorization of \(J\), at unrestricted square rank and arbitrary mixed successor lengths. It does not prove the factorization exists or produce a precursor.

For pure \(\lambda\)-power labels with an odd prime \(\lambda\), let \(u=v_\lambda(e+1)\) even when \(e+1\) has other primes. For any \(j\), the product of stripped high layers with \(j\le h\le u\) divides the \(1\bmod\lambda^j\) part of \(S\). A block with \(u\ge j\) requires strictly more of that part than
\[
p^{\lambda^u-\lambda^{j-1}}/
  \lambda^{(u-j+1)\mathbf1_{p\equiv1\bmod\lambda}} .
\]
This uses \(\Phi_{\lambda^h}(p)>p^{\varphi(\lambda^h)}\) from the positive geometric expansion. If that supported part equals 1, every such block is excluded. Joint tests can use distinct \(\lambda\) with their corresponding union, or arbitrary odd mixed labels.

## Exact controls

- For \(U=67^2\,47^4\), \(Q(67,3)=1519=7^2\cdot31\) and \(Q(47,5)=4985761=11\cdot31\cdot14621\). The artificial output \(J=\sigma(U)/31\) meets both separate divisibilities but fails the joint one. The actual output contains two factors of 31. This is a demonstration of the need to count valuations, not a proposed exact precursor.
- At \(p=23,d=21\), the layer is \(7\cdot43\cdot170689\cdot408030421\), with the largest index prime 7 occurring once and the others all \(1\bmod21\).
- At \(U=31^8\,41^2\), the high layer \(\Phi_9(31)/3=3637\cdot81343\) really consumes output supported on \(1\bmod9\).

Director developed the mixed-index layer proof and joint budget. Team Existence independently verified the pure layer bounds, joint valuation restriction and exact control. [Integer replays](check-layer-budgets.py)
