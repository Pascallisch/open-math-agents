# A global size bound from the square and quartic divisor-sum outputs

Consider a strictly primitive instance in the remaining [deficiency-three singleton lane](singleton-square-core-suppliers.md). Thus \(A=ah\) is an odd square, \(\sigma(A)=hS\), \(S=2a-3\), \(N=A p q\) for fresh odd primes \(a+2\le p<q<S\), and the actual excess is \(h(a-1)\).

**Theorem.** Uniformly over all eligible \(a,p,q\), all core exponents and all core ranks,
\[
          \log A\ll\frac{\sqrt a}{\log a},\qquad
          \omega(A)\ll\frac{\sqrt a}{(\log a)^2}.
\]
In particular \(a\gg(\log N\,\log\log N)^2\) for growing \(N\). The implied constants are absolute. These bounds permit varying \(a\) and do not exclude every singleton solution.

For the proof put \(U=\lfloor(2apq+a-2)/(a-1)\rfloor\), \(T=U^{1/4}\) and \(X=U^{1/6}\). Every complete prime power \(r^j\Vert A\) satisfies \(\sigma(r^j)\le U\) by the strict deletion inequality. Here \(U\asymp a^2\). The director obtained the sharper support cutoff \(P^+(N\sigma(N))\le S\). Indeed with \(L=a+2\) the exact relation \(S(p+q)=3pq-a+2\) and \((p-L)(q-L)\ge0\) imply
\[
                 pq\le \frac{(a+2)(2a^2+2a-8)}{a+9}<2(a-1)^2 .
\]
The difference of the cleared numerators is \(8a^2-30a+34>0\). Thus \(\sigma(r^j)<(2a-1)^2\), and square parity gives \(r\le2a-3=S\). Every output of \(A\) divides \(hS\); also \(p+1,q+1\le S-1\). The proof below uses the complete prime valuations, in addition to this common support cutoff.

## Square-exact blocks are controlled by the higher powers

Let \(M=\prod_{r^j\Vert A,\ j\ge4}r^j\). For every square-exact block, \(\Phi_3(r)=r^2+r+1\) has no prime factors congruent to 2 modulo 3. This follows from order three, with ramified possibility 3. Let \(A_-\) be the product of the square-exact input powers at primes \(2\bmod3\). Since \(\sigma(A)=SA/a\), each \(\ell^2\Vert A_-\) contributes at least \(2-v_\ell(a)\) to \(v_\ell(\sigma(A))\), and the entire left-side output at that prime comes from \(M\). Consequently \(A_-\mid a\,\sigma(M)\).

Each square-exact input prime \(r\equiv1\bmod3\) contributes one factor of 3 to \(\sigma(A)\), by direct reduction of \(\Phi_3(r)\) modulo 3. The total number of these inputs is at most \(v_3(\sigma(A))\le\log_3 U\), since \(3\nmid aS\) and each input power is bounded by \(U\). The square-exact input at 3 contributes at most 9. It follows that
\[
        A\le 9a\, M\,\sigma(M)\, U^{\log_3 U}.
\]
Even the crude \(\omega(M)\le\pi(T)\) gives \(\log A\ll T\) by Chebyshev's bound. To gain a further logarithm it suffices to bound the number of quartic inputs. Heights at least six contribute at most \(\pi(X)\) bases.

## Two global budgets for output valuations

For a set of primes \(\mathcal P\), write \(\sigma(A)_{\mathcal P}=\prod_{\ell\in\mathcal P}\ell^{v_\ell(\sigma(A))}\). Every logarithm below is natural. For \(W=\sigma(A)_{\ell\equiv1\ (15)}\), the complete valuation relation \(\sigma(A)=SA/a\) gives
\[
                              \log W\ll X+(\log U)^2 .
\]
To prove it, multiply the \(1\bmod15\) input powers and the corresponding portion of \(S\). Height at least six costs at most \(\pi(X)\log U\ll X\). Each height-two input in this class contributes an output 3. Each height-four input in it contributes an output 5 since \(\Phi_5(\ell)\equiv0\bmod5\). Thus the two counts are bounded by \(v_3(\sigma(A))+v_5(\sigma(A))\ll\log U\), using \(\log S\ll\log U\) and the input-power cap. Those inputs cost \(O((\log U)^2)\), and \(S\) costs at most \(\log S\).

Define a universal prime set independent of the putative core,
\[
        \mathcal L=\{\ell\text{ prime}:\Phi_3(\ell)\text{ has no prime factor }1\bmod15\}.
\]
At most \(O(X+(\log U)^2)\) square-exact inputs \(\ell\) of \(A\) lie outside \(\mathcal L\). Each such input supplies at least one factor to \(W\). Even when a common output prime is reused by many blocks, the multiplicities add and their number is at most \(\log W/\log 2\).

Next put \(Z=\sigma(A)_{\ell\equiv1\ (5),\ \ell\notin\mathcal L}\). The same valuation relation gives
\[
                            \log Z\ll X\log U+(\log U)^3.
\]
The input powers at height at least six again cost \(O(X)\). At height four all \(\ell\equiv1\bmod5\) charge the available valuation at 5. At height two every \(\ell\notin\mathcal L\) comes from the preceding exceptional count, so these powers cost \(O((X+(\log U)^2)\log U)\). This accounts also for primes of \(S\) by adding \(\log S\).

Consequently only \(O(X\log U+(\log U)^3)\) quartic input blocks have any output factor in the defining prime set of \(Z\): each such block adds to its multiplicity. For all remaining quartic bases \(r\), \(\Phi_5(r)\) avoids every prime \(\ell\equiv1\bmod5\) outside \(\mathcal L\).

## The two fixed upper-bound sieves

The [R107 residue-class upper-bound sieve](../../persistent-shell-and-cyclotomic-sieve/thin-cyclotomic-inputs.md), using the standard [Tao–Teräväinen sieve lemma](https://doi.org/10.1112/jlms.12663), gives
\[
  \#\{\ell\le y:\ell\in\mathcal L\}\ll y/(\log y)^{5/4}.
\]
Indeed zero is forbidden at every small prime to enforce a prime input. At primes \(t\equiv1\bmod15\), two further nonzero classes are forbidden, the primitive cube roots. By Mertens' theorem in the fixed progression, the reciprocal-prime weight of this extra class is \(\tfrac18\log\log y+O(1)\). The dimension is \(1+2/8=5/4\). Partial summation shows \(\sum_{\ell\in\mathcal L}1/\ell<\infty\).

For the remaining quartic bases, zero is again forbidden at every small prime. At each \(\ell\equiv1\bmod5\) outside \(\mathcal L\), the four primitive fifth roots are forbidden. Subtracting a set of convergent reciprocal sum preserves the full coefficient \(\tfrac14\log\log y+O(1)\) for these primes. The sieve dimension is therefore \(1+4/4=2\); the number of such prime bases \(r\le T\) is \(O(T/(\log T)^2)\). Both uses bound primes up to a fixed small power of the counting variable separately, as in R107. All moduli, polynomials, forbidden sets and sieve constants here are independent of \(a\).

Combining with the exceptional quartic inputs gives
\[
  \omega(M)\ll T/(\log T)^2+X\log U+(\log U)^3.
\]
Since each block contributes at most \(2\log U\) to \(\log(M\sigma(M))\), the result is \(\log A\ll T/\log U\). The remaining error \(O(X(\log U)^2+(\log U)^4)\) is smaller as \(U\) grows. For \(k=\omega(A)\), \(\log A\ge\log(k!)\gg k\log(k+1)\); splitting at \(k=a^{1/4}\) yields the claimed rank bound. Finally \(\log N=\log A+O(\log a)\ll\sqrt a/\log a\), which gives the lower bound for \(a\) by rearranging.

The same global estimates apply to a general odd square \(A\) with \(\sigma(A)/A=S/a\), block divisor sums at most \(U\), and \(a,S\le U^C\) for fixed \(C\). The constants can then depend on \(C\). In the square-exact first step use \(v_3(\sigma(A))\le\log_3(SU)\) in place of the sharper \(\log_3 U\); subsequent steps are unchanged. This version is most informative when \(U\) is small compared with \(A\).

The two individual polynomial sieves follow the established R107 method. The new deduction here couples the two fixed sieves through global supplier valuations, and allows a different set of exceptional input bases at each actual core. It does not prescribe any fixed squarefree shadow or common cyclotomic order. [Exact valuation controls](coupled_output_controls.py) · [Receipt](coupled_output_controls.out)
