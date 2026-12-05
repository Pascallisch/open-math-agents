# A fixed output set bounds the input blocks effectively

Let \(U\) be odd, \(\mathcal E\) a finite set of output primes and \(M=\max(\mathcal E\cup\{2\})\). Count \(t\) distinct primes dividing \(\sigma(U)\) outside \(\mathcal E\), and let \(\Omega_{\rm out}=\sum_{\ell\notin\mathcal E}v_\ell(\sigma(U))\). There is a computable bound \(H(M)\), independent of the number of input primes and the sizes of the \(t\) outside primes, such that every block \(p^e\parallel U\) with \(p>H(M)\) satisfies
\[
 \tau(e+1)-1-\mathbf1_{2\mid e+1}\ \le\ t .
\]
The sum of the left-hand sides over all \(p>H(M)\) is at most \(\Omega_{\rm out}\). For odd squares the subtraction of the indicator disappears. Thus beyond the same cutoff, one outside prime means the odd successor is prime, two mean prime or prime square, and three additionally allow a prime cube or two distinct primes. The same outside prime can be used on different input bases, so the distinct-prime count is a **per-base** bound, not a global one.

If \(t=0\), all blocks with \(e\ge2\) form an effectively finite menu, and therefore all odd squares with \(\sigma(U)\) supported on \(\mathcal E\) can be exhaustively enumerated without any rank restriction. No comparable claim is made for unrestricted singleton exponents in an arbitrary odd \(U\).

## The even-index extension and the large-base cutoff

For a block \(p^e\) with \(p\) odd, consider a cyclotomic index \(d>2\) dividing \(e+1\). The [odd-index proof](../hundredfiftyninth/odd-output-layer-budget.md) works for each odd exceptional prime and works for any nonexceptional prime whenever its residue characteristic does not divide \(d\). If \(2\mid d\), write \(d=2^j u\), \(u\) odd. Reduction modulo 2 gives \(\Phi_d(X)\equiv\Phi_u(X)^{\varphi(2^j)}\). If \(u>1\) it does not vanish at \(p=1\bmod2\), because \(X^u-1\) is separable and that residue has order 1. If \(u=1\), then \(j\ge2\) and \(\Phi_d(p)=p^{2^{j-1}}+1\equiv2\bmod8\). Thus in all cases, stripping at most one copy of the largest index prime leaves a positive integer \(Q(p,d)\) supported entirely on primes \(1\bmod d\). It exceeds 1 by the bound \((p-1)^{\varphi(d)}/P(d)\), also for a pure power of 2 with \(d>2\).

If \(Q(p,d)\) is supported on \(\mathcal E\), it has an actual prime factor there, giving \(d\le M-1\). Its possible stripped factor is at most \(d\), so \(\Phi_d(p)\) is now supported on the fixed set of primes at most \(M\). Write
\[
 \Phi_d(p)=c y^3
\]
where \(c\) is the cube-free part. This gives finitely many \(c\) and \(d\). The polynomial is squarefree, and has degree at least 2 since \(d>2\). Hence [Bérczes–Evertse–Győry, Theorem 2.1](https://arxiv.org/html/1301.7168), over \(\mathbb Q\) with only the infinite place in the place set, gives an effective bound. The exponent **3** matters: it allows degree 2 without invoking a hyperelliptic theorem that requires degree at least 3.

For an explicit conservative bound, the coefficients have absolute value at most \(2^{\varphi(d)}\) by the unit-circle roots, and \(c\le(M!)^2\). Thus the height parameter is at most \(2M\log M\). Substituting exponent 3 and polynomial degree at most \(M\) in Theorem 2.1 gives \(\log p\le F(M)\), where
\[
F(M)=(6M)^{378M^3}M^{144M^4}.
\]
For example, \(H(M)=3^{F(M)}\) suffices. It is an effective bound, not a practical search limit.

The fixed-support finiteness of an individual cyclotomic value is also a classical unit-equation argument: divide \(p-\zeta_1\) and \(p-\zeta_2\) by their constant difference for two distinct primitive roots, and subtract to obtain 1. Their valuations outside a fixed finite set vanish when the cyclotomic value is supported there. The application here is to an arbitrary-rank divisor-sum product with unknown outside primes.

## Count the outside outputs

For \(p>H(M)\), every label \(d>2\) must have an outside prime in \(Q(p,d)\). Distinct labels for the same \(p\) require distinct such primes, since the multiplicative order of \(p\bmod\ell\) is unique. This proves the first inequality. Charging one power per label, the product of all these stripped factors divides \(\sigma(U)\), so the valuation-count inequality follows even when this prime is reused at another input base.

At \(t=0\), \(e\ge2\) implies \(d=e+1>2\), so \(e+1\le M-1\) as well as \(p\le H(M)\). Enumerate those finitely many blocks, test their exact output support, and take distinct bases to enumerate the odd squares. Label 2 cannot be included in this argument: \(\Phi_2(p)=p+1\) has degree 1. For example \(p=31\) gives \(\sigma(p)=32\), and if there were infinitely many Mersenne primes then there would be infinitely many singleton inputs with output supported on \(\{2\}\). This is a limitation, not an assertion that there are infinitely many such primes.

## Exact precursor consequence

In the unique odd-exponent precursor \(AV-B\sigma(V)=1\), \(A=8633,\ B=8064,\ V=r^a U\) and \(U\) square, supposing the **cofactor** output \(\sigma(U)\) is supported on a specified \(\mathcal E\) gives an effectively finite decision procedure even if \(\sigma(r^a)\) has unspecified additional primes. The square \(U\) has finitely many possibilities by the preceding theorem. At each, write \(Y=B\sigma(U)\), \(D=AU-Y>0\). The known inverse
\[
[Y-D(r-1)]\sigma(r^{a-1})=D-1
\]
either gives \(r=AU\) when \(D=1\), which is composite, or forces \(r=1+\lfloor Y/D\rfloor\), with the geometric sum then determined. Check primality, coprimality, odd exponent and the precise equation. Thus homogeneous smooth outputs at the square cofactor can be resolved without a rank at which to stop.

Director synthesis, including the even-index extension, explicit cutoff and fixed-output precursor consequence. Team Nonexistence independently checked the square-case label argument and scope. The literature scout verified Theorem 2.1 from the primary paper and identified the classical unit-equation antecedent. [Independent square-case audit](finite-output-successor-audit.md)
