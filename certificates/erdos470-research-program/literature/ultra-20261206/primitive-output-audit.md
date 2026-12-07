# Independent audit of the size bound for odd strictly primitive abundant integers

Let \(n\) be odd and abundant, with every proper divisor deficient. Take \(b/a=\sigma(n)/n\) in lowest terms and \(U=b/(b-2a)\). Write \(L=\log(2U)\), \(B=\log(2b)\), \(X=U^{1/6}\) and \(T=U^{1/4}\). The proposed estimate
\[
                  \log n\ll T/L+B L^3
\]
holds with an absolute implied constant. This extends the [square-core proof](../../nonexistence/ultra-20261206/coupled-square-quartic-output.md) to arbitrary odd-height prime powers.

## The strict deletion bound and the two output counts

For each \(p^e\Vert n\), deleting one copy of \(p\) gives \(I(n/p)=I(n)(1-1/\sigma(p^e))\), where \(I(m)=\sigma(m)/m\). Thus \(\sigma(p^e)<U\) strictly. Also \(U\le b\) and \(a<b\). Let \(O\) be the odd-height part and \(M\) the product of even-height blocks of height at least four. Since \(n\) is odd, the number of odd-height blocks is at most \(v_2(\sigma(n))=v_2(b)\). Therefore \(\log(O\sigma(O))\ll BL\). For \(s=3,5\), the relation \(a\sigma(n)=bn\) gives \(v_s(\sigma(n))\le\log(bU)/\log s\). [Cohen, Remark 1, p. 125](https://doi.org/10.1017/S1446788700019819)

For the square-exact bases \(p\equiv2\bmod3\), their product of input powers divides \(a\sigma(OM)\). Indeed no prime \(2\bmod3\) divides any square-exact output \(\Phi_3(r)\), and \(n\mid a\sigma(n)\). The square-exact bases \(1\bmod3\) each consume one factor 3 of \(\sigma(n)\). The square-exact input at 3 contributes at most 9. Combining these observations gives
\[
                 \log n\le \log(M\sigma(M))+O(BL).
\]
Every even-height block of height at least six has base at most \(X\). Each such block contributes at most \(L\) to the logarithmic size of the input and separately to the output. By Chebyshev all such blocks together cost \(O(X)\).

Let \(W\) be the full portion of \(\sigma(n)\) supported at primes \(1\bmod15\). Since \(\sigma(n)\mid bn\), \(\log W\) is bounded by \(\log b\) plus the logarithmic size of the input at such primes. Odd heights cost \(O(BL)\), even heights of at least six cost \(O(X)\), and heights two and four at such primes charge \(v_3(\sigma(n))\) and \(v_5(\sigma(n))\), respectively. Consequently
\[
                         \log W\ll X+BL .
\]
Let \(\mathcal L\) be the universal set of primes \(t\) for which \(\Phi_3(t)\) has no prime divisor \(1\bmod15\). At most \(\log W/\log 2\) square-exact inputs lie outside \(\mathcal L\), because each contributes a factor to \(W\) counted with its multiplicity.

Let \(Z\) be the full portion of \(\sigma(n)\) supported at primes \(t\equiv1\bmod5\) outside \(\mathcal L\). Use \(\sigma(n)\mid bn\) again. The costs for the numerator \(b\), the odd heights and the heights at least six have already been bounded. Height four consumes a factor 5 at each such input. The square-exact inputs outside \(\mathcal L\) cost at most \(L\log W/\log 2\). This yields \(\log Z\ll XL+BL^2\). By counting output multiplicities again, at most \(\log Z/\log 2\) quartic inputs have a divisor of \(\Phi_5(p)\) counted in \(Z\).

## Verification of the fixed dimension-two sieve

Tao and Teräväinen's Lemma 3.2 assumes “for every prime \(p\le x\) there is a natural number \(0\le\omega(p)\ll1\)” and that a subset of integers up to \(x\) “avoids at least \(\omega(p)\) residue classes modulo \(p\) for each \(p\le x\).” Its counting bound is \(O(x\prod_{p\le x}(1-\omega(p)/p))\). The proof invokes the unconditional fundamental lemma of sieve theory. The hypothesis on Siegel zeros elsewhere in the article plays no role in Lemma 3.2. [Primary text, p. 12](https://arxiv.org/pdf/2109.06291#page=12)

In each application set \(\omega=0\) above \(y^{1/100}\) and account separately for the at most \(y^{1/100}\) small prime inputs. Every remaining prime avoids zero modulo every sieving prime. For \(\mathcal L\), the two primitive cube roots at each \(t\equiv1\bmod15\) are additional disjoint exclusions. Thus \(\omega(t)=1+2{\bf1}_{t\equiv1\ (15)}\) up to the cutoff and the product is \(O((\log y)^{-1-2/8})\). Partial summation gives \(\sum_{\ell\in\mathcal L}1/\ell<\infty\). At the quartic stage, each \(t\equiv1\bmod5\) outside \(\mathcal L\) gives four distinct primitive fifth roots in addition to zero. These moduli satisfy \(t\ge11\). Fixed-progression Mertens and reciprocal convergence give
\[
 \sum_{t\le z,\ t\equiv1\ (5),\ t\notin\mathcal L}\frac1t
               =\tfrac14\log\log z+O(1).
\]
The second sieve therefore gives \(O(T/L^2)\) prime quartic bases whose outputs avoid this set. All prime sets and polynomials are fixed independently of \(n,b,U\). Multiplying the quartic and higher-height counts by \(2L\) bounds \(\log(M\sigma(M))\) by \(O(T/L+X L^2+B L^3)\). Since \(XL^2\ll T/L\), the claimed bound follows. [Standard fixed-modulus Mertens product](https://doi.org/10.1090/S0025-5718-08-02148-0)

## Closest primary antecedents and scope

Fletcher, Nielsen and Ochem, Theorem 3, assume an odd \(N>1\) of rational abundancy \(n/d\), a fixed integer \(s\ge1\), and a finite set \(P\) of primes. All but at most \(s\) exponents \(b_j\) must satisfy \(p_j\mid(b_j+1)\) for some \(p_j\in P\). They obtain a computable bound for the least prime divisor depending on \(P,n,s\). Section 2 charges constrained prime inputs \(1\bmod\prod_{p\in P}p\) to the valuations of the numerator after removing factors common to the restricted prime list and \(N\). In their notation the resulting count is at most \(s+\sum_{p\in P}v_p(n)\). [Theorem 3 and its proof](https://www.lirmm.fr/~ochem/opn/OPNS_Adam_Pace.pdf#page=3)

For their restricted odd-perfect application with \(P=\{3,5\}\), §8.1 traces \(p\mid\Phi_3(q)\) followed by \(r\mid\Phi_5(p)\). The paper explicitly identifies the common \(1\bmod15\) class. It explains that deeper chains would be possible and limits the chain depth to obtain explicit constants. Sections 8.1 and 9.1 use the joint class plus primes below a fixed cutoff. Section 11 explicitly computes dimension two for the idealized sieve taking the entire \(1\bmod3\) or \(1\bmod5\) progression. Section 12 asks whether every sufficiently large prime must reach 3 or 5 through alternating chains, possibly within bounded depth. The present application only requires a bound on how many inputs escape. Its additional steps are the absolute-convergent universal exceptions, the two separate sums of complete output valuations, and the conversion to a bound for the whole integer at unrestricted heights. [Alternating chains, §8.1](https://www.lirmm.fr/~ochem/opn/OPNS_Adam_Pace.pdf#page=11) · [Quartic sieving primes, §9.1](https://www.lirmm.fr/~ochem/opn/OPNS_Adam_Pace.pdf#page=16) · [Idealization and questions, §§11–12](https://www.lirmm.fr/~ochem/opn/OPNS_Adam_Pace.pdf#page=19)

Yamada's Theorem 1.1 bounds the least prime factor of an odd rational-abundancy integer when the half-exponents of its constrained prime powers belong to a fixed finite set and at most \(s\) remaining bases are unrestricted. Yamada's later Theorem 1.1 extends the permitted successor exponents using a fixed prime list. Cohen's Theorem 7 bounds the relative excess of a primitive abundant integer using \(\log n\). These primary texts give no matching bound of the displayed shape for unrestricted odd \(n\). The source search establishes overlap and identifies hypotheses, without certifying exhaustive priority. [Yamada's first theorem](https://arxiv.org/pdf/math/0511410#page=2) · [Yamada's later formulation](https://arxiv.org/pdf/1609.08795#page=2) · [Cohen, Theorem 7](https://doi.org/10.1017/S1446788700019819)

## Arithmetic checks

An exact divisor sieve through \(300000\) returned 152 odd strictly primitive abundant integers from 945 to 297297. All satisfied the deletion, parity, prime-power divisibility and output-multiplicity inequalities above. Twenty-seven had a square-exact input outside \(\mathcal L\), seven had an exponent at least four, and none had a quartic input charged to \(Z\).

A separate positive example checks that the final exception actually occurs in the stated class.
\[
     n=3\cdot5\cdot7\cdot17\cdot47^4\cdot97\cdot1447\cdot5063089
       =6189926314218582466335 .
\]
Here \(\sigma(n)-2n=2653041090\). Every component satisfies \((\sigma(n)-2n)\sigma(p^e)<\sigma(n)\), so \(n\) is strictly primitive. The quartic output \(\Phi_5(47)=11\cdot31\cdot14621\) meets \(Z\) at 31 because \(\Phi_3(31)=3\cdot331\) and \(331\equiv1\bmod15\). The absolute constant in the asymptotic theorem was not estimated numerically.

## Almost all prime inputs admit a short terminating branch

The same sieve also answers a density version of the question in Fletcher, Nielsen and Ochem §12. For all but \(O(x/(\log x)^2)\) primes \(r\le x\), either starting order 3 or 5 admits a three-step chain terminating at 3 or 5. For example, after starting with \(\Phi_5(r)\), choose a prime divisor \(\ell\equiv1\bmod5\) outside \(\mathcal L\), then a prime \(t\equiv1\bmod15\) dividing \(\Phi_3(\ell)\). At \(t\), choosing order 3 produces 3 and choosing order 5 produces 5. Interchanging 3 and 5 gives the same bound for the other starting order. In the interchanged sieve the first dimension is \(1+4/8=3/2\).

More generally fix any nonempty finite set \(P\) of prime orders and \(m=\prod_{d\in P}d\). Form the union \(\mathcal L_P\), over \(d\in P\), of the sets of input primes \(t\) for which \(\Phi_d(t)\) has no prime divisor \(1\bmod m\). The sieve gives dimension \(1+(d-1)/\varphi(m)>1\) term by term, hence \(\sum_{t\in\mathcal L_P}1/t<\infty\). For each fixed starting \(e\in P\), sieving by primes \(t\equiv1\bmod e\) outside \(\mathcal L_P\) gives dimension \(1+(e-1)/\varphi(e)=2\). Thus outside \(O_P(x/(\log x)^2)\) primes \(r\le x\), the following holds simultaneously for all choices of starting index \(e\). One may select a prime \(t\mid\Phi_e(r)\) such that for every next index \(d\in P\) there is a prime \(s\mid\Phi_d(t)\) with \(s\equiv1\bmod m\). Then every \(f\in P\) divides \(\Phi_f(s)\). The choice of \(t\) therefore works even when the second index is chosen afterwards. The assertion is existential in the choice of outgoing prime divisors, and the exceptional set may be infinite. [Fletcher–Nielsen–Ochem, §12](https://www.lirmm.fr/~ochem/opn/OPNS_Adam_Pace.pdf#page=19)
