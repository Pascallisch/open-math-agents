# An effective and rank-free two-slice theorem for the exact precursor

Let \(A=8633\), \(B=8064\), and let the odd integer \(V\), coprime to \(906465\), satisfy \(AV-B\sigma(V)=1\). Select an odd-exponent prime block \(r^a\parallel V\) and write \(U=V/r^a=K_0 Z^2\) with \(K_0\) squarefree. There is no bound on the number of odd-exponent primes in the specified \(K_0\), or on the rank and prime exponents of \(Z\). Fix \(K_0\) and a positive rational \(C\), and assume \(U\le C r^a\).

- At each specified odd \(a\ge3\), all possible \(r,Z,V\) can be found by a finite exact algorithm.
- At each specified prime \(r\), the same holds for \(a,Z,V\), including \(a=1\).
- The second result gives a uniform-in-\(r\) growth bound, not an absolute bound on \(r\). With \(L=A K_0(1+A C)\) one may take
  \[
  a\le 1+4\cdot16^{54272}L^{12800}r^{38400}/\log r.
  \]

The two slices do **not** give joint finiteness or nonexistence when \(r,a\) both vary. Nor do they cover unrestricted ratios \(U/r^a\) or unrestricted \(K_0\).

## Algebra

Put \(R_j(x)=1+x+\cdots+x^j\) and \(D=AU-B\sigma(U)>0\), using the lower abundancy of \(U\) than \(V\). Multiplicativity and \(R_a=1+rR_{a-1}\) give
\[
D R_a(r)-AU R_{a-1}(r)=1,\qquad k=(D-1)/R_{a-1}(r)\in\mathbb Z_{\ge0}.
\]
The value \(k=0\) would force \(AU=r\), impossible. The resulting identities are
\[
AU=r+kR_a(r),\qquad B\sigma(U)=r-1+kr^a.
\]
Reduction modulo \(r\) in the first identity proves \(r\nmid k\). We have \(0<k<AC\), from \(R_a(r)>r^a\) and the ratio condition.

## Fixing the exponent

For each of finitely many \(k\), set \(F(x)=kR_a(x)+x\) and \(G(x)=(x-1)F(x)=k x^{a+1}+x^2-x-k\). A repeated root of \(G\) would be a root of
\[
(a+1)G-xG'=(a-1)x^2-a x-(a+1)k .
\]
This quadratic has one negative root and one root greater than 1. At the negative root \(G'=k(a+1)x^a+2x-1<0\), since \(a\) is odd. At the root above 1 it is positive. Hence \(G\), and therefore \(F\), has no repeated root over \(\mathbb C\). The twist
\[
(AK_0 Z)^2=AK_0 F(r)
\]
has degree \(a\ge3\) and is squarefree. Its integral points are effectively bounded by Bérczes–Evertse–Győry, Theorem 2.2. Primality and exact divisor-sum verification then filter the finite output. This argument includes the cubic \(a=3\) and does not use Faltings.

## Fixing the prime and allowing the exponent to vary

Multiplying the same identity by \(r-1\) and writing \(a+1=4b+2\eta\), \(\eta\in\{0,1\}\), \(T=r^b\), gives
\[
AK_0(r-1)Z^2=k r^{2\eta}T^4+r^2-r-k .
\]
The constant term is nonzero because \(r\nmid k\), so the quartic is squarefree in characteristic zero. Multiplying through by \(AK_0(r-1)\) puts it in the same effective theorem. For fixed \(r,k,\eta\) the theorem bounds \(T\), which bounds \(b\) and hence \(a\).

For the explicit growth estimate, in Theorem 2.2 take \(K=\mathbb Q\), \(S=\{\infty\}\), coefficient of the square equal to 1, and degree \(n=4\). If \(H\) is the maximum of 1 and the absolute integer coefficients of the twisted quartic, the theorem gives \(\log T\le16^{212\cdot4^4} H^{50\cdot4^4}\). We have \(H\le L r^3\), and \(a\le 1+4\log T/\log r\). This yields the displayed bound. It is a proof of effectiveness rather than a practical search ceiling.

Director synthesis, with an [independent algebra and scope audit](two-slice-effective-audit.md) by Team Nonexistence and primary-source audit by the literature scout. Earlier auxiliary identity credits are in the [previous proof](../hundredfiftyfourth/dominant-odd-block.md). The effective source is [Bérczes, Evertse and Győry, 2013, Theorem 2.2](https://arxiv.org/pdf/1301.7168#page=4), which allows reducible polynomials with simple roots. The classical effective predecessor is [Baker, 1969](https://doi.org/10.1017/S0305004100044418). Team Nonexistence's separate exact divisor-supply and inequality checks are [recorded here](8633-k-exact-divisor-restrictions.md).
