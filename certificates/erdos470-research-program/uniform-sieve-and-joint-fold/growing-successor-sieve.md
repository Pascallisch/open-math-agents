# A convergent prime reciprocal sum with growing cyclotomic order

Let \(\chi\) be a fixed nontrivial primitive quadratic character of conductor \(f\), and fix a finite set of exempt primes. Write \(A_v\) for the prime bases \(p\) for which \(\Phi_v(p)\) has no nonexempt odd prime factor \(\ell\) with \(\chi(\ell)=-1\), where \(v\) is prime. Exclude any \(v\) for which \(\chi\) is trivial on the reduced classes \(\ell\equiv1\pmod v\) modulo \(\mathrm{lcm}(f,v)\). For odd prime \(v\), primitivity says that this exception occurs only when \(f=v\). Below we use odd \(v\).

For every fixed \(0<\eta<1/2\), put
\[
 A=\{p:\ p\in A_v\text{ for some nonexceptional odd prime }v\le(\log p)^\eta\}.
\]
For any \(0<\lambda<1-2\eta\),
\[
       \#\{p\le x:p\in A\}
       \ll_{f,\eta,\lambda} \frac{x}{(\log x)^{1+(1-\lambda)/2-\eta}},
       \qquad \sum_{p\in A}\frac1p<\infty .
\]
The implied bound may also depend on the finite exempt set. Constants from Siegel–Walfisz may be ineffective. The concrete choice \(\eta=1/8,\lambda=1/4\) gives exponent \(5/4\) in the denominator.

## Uniform large-sieve proof

Fix \(x\) and one nonexceptional \(v\le(\log x)^\eta\). Set \(z=x^{1/4}\), \(y=z^c\) for a sufficiently small absolute constant \(c>0\). Ignore \(p\le y\). For every prime \(\ell\le y\) forbid residue zero. For each nonexempt inert \(\ell\equiv1\bmod v\), also forbid the \(v-1\) distinct nonzero roots of \(\Phi_v\). Thus the forbidden count \(\omega(\ell)\) is 1 or \(v\) and is strictly less than \(\ell\).

For completeness, the additive large sieve implies a cardinality bound \(O(x+z^2)/G(z)\), where
\[
      G(z)=\sum_{\substack{d\le z\\d\ {\rm squarefree},\ \ell\mid d\Rightarrow\ell\le y}}
                    \prod_{\ell\mid d}\frac{\omega(\ell)}{\ell-\omega(\ell)}.
\]
On each residue field take the function equal to \(\omega(\ell)/(\ell-\omega(\ell))\) on the allowed classes and \(-1\) on the omitted ones. Its mean is zero and its mean square is \(\omega(\ell)/(\ell-\omega(\ell))\). The product over \(\ell\mid d\) has Fourier support on the primitive frequencies modulo \(d\), and mean square the product of the same factors by CRT. It is constant on the sifted input set, with that same product as its value. Apply Cauchy–Schwarz to this identity and sum over \(d\) using the additive large-sieve inequality. This argument does not require \(\omega(\ell)\) to be bounded independently of \(v\). [Montgomery–Vaughan, *The large sieve*](https://www.cambridge.org/core/journals/mathematika/article/abs/large-sieve/2B0269C6D6662EED351C6C06AA8D62ED)

The full Euler product for \(G\) is \(\prod_{\ell\le y}(1-\omega(\ell)/\ell)^{-1}\). Normalize the terms of this finite product to a probability measure on its squarefree products \(d\). Then \(\mathbb E\log d=\sum_{\ell\le y}\omega(\ell)\log\ell/\ell\), and this is \(O(\log y)\) uniformly in \(v\). In fact the base-prime contribution is \(O(\log y)\). For the extra contribution up to \(v^2\), summing over the integers \(1+kv\) instead of primes bounds it by \(O((\log v)^2)\). Above \(v^2\), Brun–Titchmarsh bounds \(\pi(t;v,1)\) by \(4t/((v-1)\log t)\). Partial summation bounds the weighted extra contribution by \(O(\log y)\). Taking \(c\) small, Markov's inequality places at least half the Euler mass at \(d\le z\).

To bound that product below, set \(t_0=\exp((\log x)^\lambda)\). For \(t\ge t_0\), the modulus \(\mathrm{lcm}(f,v)\) is bounded by a fixed power of \(\log t\), uniformly in our \(v\). Among the reduced classes over 1 mod \(v\), exactly half are inert by the nonexceptional character hypothesis. There are \(O_f(1)\) such classes, each covered by Siegel–Walfisz. Partial summation over \((t_0,y]\) gives
\[
       (v-1)\!\sum_{\substack{t_0<\ell\le y\\ \ell\equiv1\bmod v,\ \chi(\ell)=-1}}\frac1\ell
       =\tfrac12(\log\log y-\log\log t_0)+O_{f,\eta,\lambda}(1).
\]
Indeed the weighted error is at most \(O_f(v)\) times the integral of the uniform exponential error divided by \(t\), with endpoint terms of the same scale. Since \(v\le(\log x)^\eta\), that error is bounded uniformly. Ignoring the fixed exempt primes does not change the bound. Adding the ordinary Mertens sum yields \(G(z)\gg(\log x)^{1+(1-\lambda)/2}\). Union over at most \((\log x)^\eta\) choices of \(v\) and add the negligible small-input contribution \(O(y)\). Partial summation then proves convergence. [Siegel–Walfisz statement, Chapman–Chow](https://wrap.warwick.ac.uk/id/eprint/195534/1/arithmetic-ramsey-theory-over-the-primes.pdf#page=6)

## High-gap application even when the actual excess varies

Let \(N=XU\) be odd abundant, with a fixed deficient unitary prefix \(X\), least tail prime \(q=P^-(U)>E=\sigma(N)-2N>0\), and squarefree kernel \(K\) of \(N\). For every odd \(\ell\mid\sigma(U)\) with \(\ell\nmid2X\), one has \(\ell\nmid E\). Otherwise the defining equality forces \(\ell\mid N\), but \(\ell\le E<q\) rules out \(\ell\mid U\), and \(\ell\nmid X\) already. The same equality now excludes \(\ell\mid N\), and \(2N\equiv-E\bmod\ell\) gives \((-2EK/\ell)=1\).

Fix \(d=\operatorname{sf}(2EK)\), its squarefree part, without fixing \(E\) itself. The allowed tail bases are constrained by the fixed character of \(\mathbb Q(\sqrt{-d})\), with the factors of \(2X\) exempt. Suppose each fresh exponent \(a\) has a nonexceptional odd prime divisor \(v\mid a+1\) with \(v\le(\log p)^\eta\) at that base \(p\). Its \(\Phi_v(p)\) divides \(\sigma(U)\). The eligible prime reciprocal sum therefore converges. At sufficiently large \(q\), the saturated product over these bases beyond \(q\) is arbitrarily close to 1 and cannot raise the fixed \(I(X)<2\) to abundance. This excludes that full slice of the high-gap problem, with both excess and rank varying. For \(q>d\), every fresh exponent is even because an odd-exponent base would divide \(d\) and could not be cancelled by \(2E\).

For \(X=40005\) and \(U\) square, the high-gap equation has \(E=6m\) and \(d=\operatorname{sf}(13335m_0)\), \(m_0=\operatorname{sf}(m)\). The necessary identity \(m\equiv3U\bmod13\) implies \((m_0/13)=1\). An exceptional index \(v\) can occur only for \(v\equiv3\bmod4,\ v\ne13,\ (v/13)=1\) and \(m_0=\operatorname{sf}(13335v)\). The case \(v=3,\ m_0=4445\) passes these restrictions and remains open.

In the exact C231 equation with fixed kernel \(K\) the field is instead determined by \(-77K\); both 7 and 11 are factors, so no odd prime order is exceptional. With a fixed deficient cofactor prefix, the same argument excludes sufficiently rough continuations satisfying the growing-index condition. It does not address varying characters, exceptional indices, or all larger unrelated indices.

The weighted denominator and Markov strategy have an earlier project antecedent in the odd-excess height work. The director supplied this narrow uniform formulation and combined it with the high-gap moving-excess character. Team Nonexistence audited the variable-excess reduction, and the literature scout independently audited the growing-index sieve. [Previous weighted sieve](prior-odd-excess-height.md) · [Uniform-sieve audit](growing-order-sieve-audit.md) · [High-gap character audit](high-gap-variable-excess-character.md)

## Two further scopes

**Slowly growing fields.** The same proof allows \(d\) to vary. Fix \(\gamma,\eta>0\) with \(\gamma+\eta<1/2\), and allow the squarefree \(d\le(\log p)^\gamma\) and the nonexceptional \(v\le(\log p)^\eta\) at each input. Choose \(0<\lambda<1-2(\gamma+\eta)\). In the proof for \(p\le x\), the conductors satisfy \(f\le4(\log x)^\gamma\). For \(t\ge t_0\), the moduli \(\mathrm{lcm}(f,v)\) are still below a fixed power of \(\log t\). The number of inert classes is \(O(f)\), and multiplying the uniform Siegel–Walfisz error by \(O(fv)\) still leaves a uniform bounded weighted error. The Markov step uses the same absolute Brun–Titchmarsh estimate and is unchanged. Union over at most \((\log x)^{\gamma+\eta}\) pairs \((d,v)\) gives a counting exponent \(1+(1-\lambda)/2-\gamma-\eta>1\), so the reciprocal sums still converge. This permits both the character and the successor index to grow in the high-gap application as long as \(d\le(\log q)^\gamma\) at the least tail prime. The old prefix \(X\) and its exempt primes remain fixed.

**Pure exceptional successors at \(X=40005\) are impossible.** Put \(A=13335=3\cdot5\cdot7\cdot127\), \(B=13312\) so that \(B\sigma(U)-AU=m\). If the odd prime conductor is \(v=d\), then \(\operatorname{sf}(m)=\operatorname{sf}(Av)\) in the square-tail slice and \(A/\gcd(A,v)\) divides \(m\). Since \((A,B)=1\), it also divides \(\sigma(U)\). For \(v\ne3\) this forces the output prime 3, which cannot occur in a block with exponent successor \(v^b\): modulo 3 a block at base 1 has length \(v^b\not\equiv0\), and at base \(-1\) its sum is 1. For \(v=3\) the forced output prime is 5. At base 1 modulo 5 the length \(3^b\) is a unit, and at any other unit the order is 2 or 4, neither dividing \(3^b\). This eliminates every pure exceptional-order tail. If mixed successors are allowed, the same forcing of 3 or 5 requires at least one block with a nonexceptional divisor 3 or 5 of its exponent plus one (the exponents are even in this slice). It does not force a positive fraction of the reciprocal mass into those blocks.

The director supplied both extensions, with independent review of the pure-index proof by Team Nonexistence. The slowly growing character adaptation also follows the earlier odd-excess height work and does not require effective constants.
