# A convergent reciprocal sum for cyclotomic input primes

For the excess-six construction \(N=231t\) with \(\gcd(t,1155)=1\), the exact equation is \(64\sigma(t)=77t+1\). Write \(t=Kx^2\) with \(K\) odd squarefree. Every odd prime \(\ell\) dividing \(\sigma(t)\) is prime to \(77Kx\) and satisfies
\[
                  \left(\frac{-77K}{\ell}\right)=1 .
\]
Indeed \(77Kx^2\equiv-1\pmod\ell\). In particular, if the full block \(q^a\) is in \(t\), for each odd prime \(v\mid a+1\), \(\Phi_v(q)=1+q+\cdots+q^{v-1}\) divides \(\sigma(t)\) and has no inert odd prime factor for \(-77K\). Having no inert factor is stronger than the corresponding Jacobi symbol being \(+1\).

## An upper bound for a fixed kernel and prime exponent divisor

Fix odd squarefree \(K\) coprime to \(77\) and an **odd prime** \(v\). Let \(A_{K,v}\) be the set of prime inputs \(q\) for which every odd prime factor of \(\Phi_v(q)\) avoids the inert primes for \(-77K\). This definition allows ramified factors, so it is an upper set for inputs in the exact equation. Then
\[
 \#\{q\le X:q\in A_{K,v}\}
     \ll_{K,v}\frac{X}{(\log X)^{3/2}},
       \qquad
 \sum_{\substack{q>Y\\q\in A_{K,v}}}\frac1q
     \ll_{K,v}\frac1{\sqrt{\log Y}}.
\]

To prove this, let \(\mathcal L\) consist of the inert primes \(\ell\equiv1\bmod v\) not dividing \(154Kv\). Among the reduced classes mod \(\operatorname{lcm}(4\cdot77K,v)\) that are 1 mod \(v\), exactly half have character \(-1\). To see the equality, take \(L\in\{7,11\}\) different from \(v\); multiply each class by a fixed unit that is 1 at the other prime factors, 1 mod \(4\) and mod \(v\), and a nonsquare mod \(L\). The Chinese remainder theorem gives this unit and reciprocity shows that it switches the sign. The prime number theorem and Mertens' formula in fixed progressions consequently give
\[
   \sum_{\substack{\ell\le z\\\ell\in\mathcal L}}\frac1\ell
       =\frac{\log\log z}{2(v-1)}+O_{K,v}(1).
\]
For each \(\ell\in\mathcal L\), the polynomial \(\Phi_v\) has \(v-1\) distinct nonzero roots modulo \(\ell\). They are precisely the nonidentity \(v\)-th roots of unity. For prime \(q>X^{1/100}\), sieve the integers \(q\le X\) by forbidding zero modulo every prime \(\ell\le X^{1/100}\), and by forbidding those \(v-1\) roots at each such \(\ell\in\mathcal L\). The number of forbidden residues is at most \(v\). The omitted small input primes contribute \(O(X^{1/100})\).

The standard upper-bound sieve for forbidden residue classes gives an upper estimate \(O_v(X\prod_{\ell\le z}(1-\omega(\ell)/\ell))\), with \(z=X^{1/100}\) and \(\omega(\ell)=1+(v-1)1_{\mathcal L}(\ell)\). The logarithm of the product is \(-\tfrac32\log\log z+O_{K,v}(1)\) by the last display, ordinary Mertens and the convergence of the sum of \(1/\ell^2\). This proves the counting estimate. Partial summation gives the reciprocal estimate. [Tao–Teräväinen, Lemma 3.2](https://doi.org/10.1112/jlms.12663)

This uses \(v\) prime. A composite cyclotomic index can contain the entire character conductor, breaking the sign switch on primes congruent to 1 modulo that index. The estimate is for fixed \(K,v\). It remains an upper bound in any fixed reduced class for the input \(q\), though it does not assert an asymptotic or even infinitude of admissible inputs.

## Consequences for the exact equation

Let \(V\) be any fixed finite set of odd primes, and fix an odd cofactor prefix \(T\) with \(I(T)=\sigma(T)/T<77/64\). Assume any putative continuation \(t\) keeps the full blocks of \(T\), has squarefree kernel \(K\), and has the property that for every new base \(q\) some \(v\in V\) divides its exponent plus one. Such new bases must lie in \(\bigcup_{v\in V} A_{K,v}\), a set with convergent reciprocal sum. The saturated factor \(q/(q-1)\) bounds the abundancy contribution of a new prime at every exponent. Therefore
\[
  \log\!\frac{I(t)}{I(T)}
   <\sum_{\substack{q>Y\\q\in\bigcup_{v\in V} A_{K,v}}}
           -\log(1-1/q),
\]
if the continuation uses only bases greater than \(Y\). The right side tends to zero. For all sufficiently large \(Y\) it cannot raise \(I(T)\) to \(77/64\), so the entire family is excluded. This gives a bound on the smallest fresh prime depending on \(T,K,V\), regardless of how many fresh bases or how large the exponents become. It includes bounded exponents of the new square blocks, and also the unbounded case in which each such exponent is \(2\bmod6\). It does not control the regime when \(v\) can grow without a fixed finite menu.

In the singleton-kernel \(231t\) lane, there must be at least one input square block supplying a factor \(3\), so at least one base lies in \(A_{K,3}\). The sieve alone leaves that possibility, and the actual equality stays open.

## An initially unknown shared prime index

There is also a finite reduction when every new block has exponent \(v^b-1\) for a **single initially unknown odd prime** \(v\), with \(b\ge1\) allowed to vary by block. This is the earlier exponent-stripping argument applied to the C231 cofactor equation. Write \(t=TU\). If \(v\nmid U\), Fermat's theorem gives \(U\equiv1\bmod v\). Each geometric sum \(\sigma(q^{v^b-1})\) is 0 modulo \(v\) when \(q\equiv1\bmod v\), and 1 otherwise. If \(v\mid U\), its own prime-power block still has divisor sum 1 modulo \(v\), so in both cases \(\sigma(U)\equiv0\) or \(1\bmod v\). The defining equation forces
\[
 v\mid (77T+1)(77T+1-64\sigma(T))\quad(v\nmid U),
 \qquad
 v\mid 64\sigma(T)-1\quad(v\mid U).
\]
These are fixed positive integers when \(I(T)<77/64\). All choices for \(v\) therefore lie in one finite set, and the preceding reciprocal argument applies even though neither \(v\) nor the exponents were fixed in advance. This says nothing about unrelated large prime divisors of the exponents plus one.

Team Existence supplied the inert-output obstruction and an even-valuation countercontrol to aggregate Jacobi screening. The director derived the residue-class sieve, counted all inert classes and combined its convergent tail with strict saturated abundancy. Team Existence and the literature scout independently checked the mechanism, and the scout checked the exact sieve reference. [Inert-output example](fixed-singleton-output-control.md)


## Antecedents

The same dimension-3/2 sieve was previously proved in the excess-22 setting. The common-index reduction follows Team Nonexistence's general exponent-stripping method. The present application treats every fixed squarefree kernel in the exact C231 equation, where the two fixed factors 7 and 11 prevent an exceptional odd prime index. The original large-sieve proof and general exponent-stripping argument remain credited. [Prior excess-22 sieve](prior-excess22-reciprocal-sieve.md) · [Prior exponent stripping](prior-exponent-stripping.md) · [Independent audit](c231-fixed-exponent-sieve-audit.md)
