# Factor-level sieving on the Gaussian successor lane

Director extension of the [complete two-numerator-prime screen](../hundredfiftysecond/all-factor-signature-density.md), independently reviewed below. The exact predecessor equation is \(8633V-8064\sigma(V)=1\), and \(r\) is the **unique** odd-exponent prime of \(V\), with exponent \(a\) and even successor \(m=a+1\). The previous Gaussian residue pair passes every numerator-prime signature in the difficult lane \(m\equiv2\bmod4\). This proof uses individual output primes, not the aggregate Jacobi symbols, and works in this lane without bounding the other exponents or the total rank.

Let \(\mathcal W\) be any fixed finite set of distinct divisors greater than 1 required of \(m\). Put \(A=8633=89\cdot97\),
\[
 b=\#\{w\in\mathcal W:w\text{ even, or } (w\text{ odd and }A\nmid w)\},
 \qquad\kappa=1+b/2.
\]
Then the number of possible r at most X is
\[
 \ll_{\mathcal W} X/(\log X)^\kappa .
\]
In particular if \(6\mid m\), the three factors \(r+1,r^2+r+1,r^2-r+1\) give \(\kappa=5/2\), not the \(3/2\) obtained from \(r+1\) alone. At \(12\mid m\), the five distinct indices give \(7/2\). For \(m=2\cdot3^k\) or any multiple of that fixed value, the guaranteed exponent is \(k+3/2\). These bounds work even when the two-adic valuation is one, since then the relevant even orders have only one factor 2. The estimate is uniform over exponents a with the specified divisibilities, but not over an expanding set \(\mathcal W\).

### Local sieve classes

Consider primes \(p\) outside the finite set dividing \(2A\prod_{w\in\mathcal W}w\), and omit also finitely many small primes as needed. All roots of \(\Phi_w\) in the units mod p have exact order w. Since \(Ar\) is a square at every odd output prime, a root is forbidden as follows:
- For odd w, the input r is a square, by odd order. When \(p\equiv1\pmod w\) and \((A/p)=-1\), all \(\varphi(w)\) such roots are forbidden.
- For even w with \(j=v_2(w)\), the input r of exact order w has Legendre sign \((-1)^{(p-1)/w}=(-1)^{(p-1)/2^j}\). This follows by writing a primitive order-w unit using a primitive root of the field; its exponent within the order-w subgroup is odd. Thus at \(p\equiv1\pmod w\) all \(\varphi(w)\) such roots are forbidden precisely when this sign times \((A/p)\) is negative.
- For prime r larger than the sieve limit the residue 0 is forbidden too.

All of these root classes are disjoint at fixed p by distinct exact orders. At an odd index w, the character \((A/p)\) is nontrivial on reduced classes \(p\equiv1\bmod w\) precisely if w does not include both 89 and 97. In that case half those classes have negative sign, giving mean \(1/2\) after multiplying by \(\varphi(w)\) roots. If w includes both numerator primes, the character is positive throughout, giving zero. At an even index w, the additional bit of p modulo \(2^{j+1}\) is free when p is constrained modulo w; it flips the input sign independently of the odd conductor A. Hence that combined sign is always negative on half the classes of the progression. Every even index gives mean \(1/2\). Including residue 0 gives the claimed \(\kappa\). A standalone [exact CRT check](check-local-orders.py) verifies several such means including both numerators in the order, where odd and even indices differ.

### Upper bound and the arithmetic inputs

Let \(\rho(p)\) count the forbidden classes above and \(g(p)=\rho(p)/p\). Use only primes greater than a fixed bound so \(0<g(p)<1/2\). By the fixed-modulus Mertens theorem for prime progressions,
\[
 \sum_{p<z} g(p)=\kappa\log\log z+O_{\mathcal W}(1),
 \qquad \prod_{p<z}(1-g(p))\asymp_{\mathcal W}(\log z)^{-\kappa}.
\]
These are applied to one fixed finite modulus depending on \(\mathcal W\), not to growing orders or varying fields. The same upper-bound result follows from the usual Selberg elementary square weights. For clarity, here is the entire deduction once these standard prime progression estimates are given.

For squarefree d in the selected primes put \(h(p)=g(p)/(1-g(p))\) and extend \(g,h,\rho\) multiplicatively. For z a small power of X, let \(G(z)=\sum_{d\le z}h(d)\) over that squarefree support. To see \(G(z)\gg_{\mathcal W}(\log z)^\kappa\), choose a much smaller \(y=z^\eta\), with fixed \(\eta>0\), and normalize the unrestricted product weights \(h(d)\) on products of the primes up to y by \(\prod_{p\le y}(1+h(p))\). A prime p is selected with probability \(g(p)\), so the expected \(\log d\) is \(\sum_{p\le y}g(p)\log p\ll_{\mathcal W}\log y\). Taking \(\eta\) sufficiently small, Markov's inequality leaves at least half the product mass on \(d\le z\). The product itself is comparable to \((\log y)^\kappa\).

For weights \(\lambda_d\) supported on squarefree \(d\le z\) with \(\lambda_1=1\), count with the square of the sum of weights over d on which the integer hits the forbidden class at each prime dividing d. Unsifted integers have square weight exactly 1. The Chinese remainder theorem gives main quadratic form \(\sum_{d,e}\lambda_d\lambda_e g([d,e])\) times X, with absolute error at most \(\sum_{d,e}|\lambda_d\lambda_e|\rho([d,e])\). Writing \(y_k=\sum_{k\mid d}g(d)\lambda_d\), expansion at shared primes gives the quadratic form \(\sum_k y_k^2/h(k)\). Set \(y_k=\mu(k)h(k)/G(z)\); finite Möbius inversion gives \(\lambda_1=1\), main form \(1/G(z)\), and
\[
 |\lambda_d|\le h(d)/g(d)=\prod_{p\mid d}(1-g(p))^{-1}\ll_{\mathcal W,\epsilon}d^\epsilon .
\]
The last bound and \(\rho([d,e])\ll_{\mathcal W,\epsilon}[d,e]^\epsilon\) follow from bounded \(\rho(p)\). Thus \(z=X^{1/5}\) makes the error \(O_{\mathcal W,\epsilon}(z^{2+4\epsilon})\), negligible. Prime input r at most z costs at most z further cases. This proves the claimed bound without a lower-bound sieve or any unproved simultaneous-primes input.

The result excludes almost all possible input primes in several low-successor subfamilies, quantitatively and not just below a cutoff. It still allows arbitrarily large thin sets. It does not assert even one exact precursor, or rule out the unique-kernel branch or more general kernels.
