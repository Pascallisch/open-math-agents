# Output multiplicities for odd first abundance and a common-order bound

## All ranks, heights and excesses

Let \(n\) be odd and strictly primitive abundant, \(E=\sigma(n)-2n>0,\ U=\sigma(n)/E\). Write \(\sigma(n)/n=b/a\) in lowest terms and put \(L=\log(2U)\), \(H=\log(2b)\). Then with an absolute constant
\[
                   \log n\ll \frac{U^{1/4}}{L}+H L .
\]
The director extended the [square/quartic proof](coupled-square-quartic-output.md) to all exponents, initially with error \(HL^3\). The multiplicity estimate below yields \(HL\).

Every full input block divisor sum is strictly below \(U\) by the one-occurrence deletion inequality. Since \(n\) is odd, the number of blocks of odd height is at most \(v_2(\sigma(n))=v_2(b)\ll H\). Also \(v_3(\sigma(n)),v_5(\sigma(n))\ll L+H\) since each full power is below \(U\) and \(\sigma(n)=bn/a\). Mark all odd-height and all even-height-at-least-four blocks in a single product \(M\). The residual blocks are square-exact. The square/quartic proof gives
\[
           n\le9a\, M\sigma(M)\,U^{v_3(\sigma(n))}.
\]
Indeed the square-exact input powers on primes \(2\bmod3\) divide \(a\sigma(M)\), and the square-exact inputs \(1\bmod3\) each charge an output 3.

Use \(X=U^{1/6},\ T=U^{1/4}\) and the same two output products \(W,Z\) and universal set \(\mathcal L\) as in the square/quartic proof. Thus \(W\) keeps all output valuations at primes \(1\bmod15\), and \(Z\) keeps those at primes \(1\bmod5\) outside \(\mathcal L\), where \(\ell\in\mathcal L\) means \(\ell\) is prime and \(\Phi_3(\ell)\) has no \(1\bmod15\) prime factor. It suffices to consider large \(U\) for logarithmic comparisons; on any bounded range of \(U\) the number and sizes of all distinct input prime powers are bounded by a constant.

For an arbitrary divisor \(D\) of \(\sigma(n)\), the total prime multiplicity satisfies
\[
               \Omega(D)\ll H+\frac{X}{L}+\frac{\log D}{L}.
\]
At \(\ell\le X\), sum \(v_\ell(\sigma(n))\le v_\ell(b)+v_\ell(n)\) and use \(v_\ell(n)\le L/\log\ell\). Here \(\Omega(b)\ll H\) and \(\sum_{\ell\le X,\ \ell\ {\rm prime}}1/\log\ell\ll X/(\log X)^2\), by splitting at \(\sqrt X\) and applying Chebyshev to the upper part. Above \(X\), every prime factor costs at least \(\log X\asymp L\).

The valuation relation gives \(\log W\ll X+(H+L)L\). The odd-height inputs in \(W\)'s prime class cost \(O(HL)\), the heights at least six cost \(O(X)\), and heights two or four in the class charge output 3 or 5. The numerator \(b\) contributes at most \(\log b\). Therefore \(\Omega(W)\ll X/L+H+L\). This bounds the number of square-exact inputs outside \(\mathcal L\), because each supplies one factor to \(W\), with multiplicity counted even at a repeated output prime.

Likewise \(\log Z\ll X+(H+L)L\). Odd heights and heights at least six have the preceding costs. Height-four inputs in \(Z\)'s prime class charge 5, and square-exact inputs outside \(\mathcal L\) now cost at most \(\Omega(W)L\). It follows that \(\Omega(Z)\ll X/L+H+L\). Each quartic input whose \(\Phi_5\) has a factor in the prime set of \(Z\) charges one such multiplicity. All remaining quartic bases lie in the fixed dimension-two sieve set of the preceding proof, and number \(O(T/L^2)\).

Combining gives \(\log(M\sigma(M))\ll T/L+X+(H+L)L\), counting odd heights by \(H\), high even bases by \(\pi(X)\), and square-exact blocks outside \(M\) as above. Since \(a<b\) and \(X+L^2\ll T/L\) for growing \(U\), the displayed theorem follows.

If \(e=E/\gcd(n,E)\le U^C\) at a fixed \(C\), then \(b=eU\), so \(H\ll_C L\). Hence \(U\gg_C(\log n\,\log\log n)^4\) as \(n\) grows. The exact identity \(E/n=2/(U-1)\) gives \(E/n\ll_C(\log n\,\log\log n)^{-4}\). Large reduced absolute excess remains outside this corollary. The unconditional inequality itself applies at every positive excess.

## A different bound for every prime successor divisor

Let \(A\) be any integer whose full prime powers \(r^j\Vert A\) are at most \(U>1\), and write \(\sigma(A)/A=S/a\) (reduction is optional). For each fixed prime \(v\), write \(j+1=v^t m\), \(v\nmid m\), separately at every block, and define
\[
                       B_v=\prod_{r^j\Vert A}r^{m-1}.
\]
One has the explicit inequality
\[
          A\ \le\ S\, v^{v_v(A)}\,U^{v_v(\sigma(A))}\, B_v^2 .
\]
Indeed \(\sigma(r^j)=\sigma(r^{m-1})\prod_{i=0}^{t-1}\Phi_v(r^{m v^i})\). Every prime in the extra factors is \(v\) or is \(1\bmod v\), by the multiplicative order. Consequently the product of all input powers at primes other than \(v\) or \(1\bmod v\) divides \(a\sigma(B_v)\), by \(\sigma(A)=SA/a\). At bases \(r\equiv1\bmod v\) with \(t\ge1\), each charges at least one output valuation at \(v\), and every such input power is at most \(U\). The other \(1\bmod v\) input powers are wholly included in \(B_v\). The possible input power at \(v\) is \(v^{v_v(A)}\). Finally \(B_v\mid A\), hence \(\sigma(B_v)/B_v\le \sigma(A)/A=S/a\), giving the claimed inequality.

Write \(H_v\) for the product of all blocks whose successor \(j+1\) is not divisible by \(v\). For an odd \(v\), \(B_v\le A^{1/v}H_v^{1-1/v}\) yields
\[
 H_v\ \ge\
 \frac{A^{(v-2)/(2v-2)}}
 {(S\,v^{v_v(A)}U^{v_v(\sigma(A))})^{v/(2v-2)}}.
\]
In particular if every successor is divisible by the same initially unknown odd prime \(v\), then \(A^{1-2/v}\le S\,v^{v_v(A)}U^{v_v(\sigma(A))}\). In the remaining \(d=3\) singleton application \(S\ll a,\ U\ll a^2,\ v^{v_v(A)}\le U,\ v_v(\sigma(A))\ll\log a\). Therefore \(\log A\ll(\log a)^2\), uniformly in the common prime \(v\). If \(v\nmid A\sigma(A)\), the stronger \(A^{1-2/v}\le S\) holds directly. This argument works with arbitrary additional factors in every successor.
