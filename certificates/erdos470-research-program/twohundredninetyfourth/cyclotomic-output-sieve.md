# Actual cyclotomic output gives a global sieve for the sole odd-exponent prime

Suppose an odd solution of exact excess two has
\[
 N=Uq^a,\quad \gcd(U,q)=1,\quad q\text{ an odd prime},\quad
 U=Z^G,\ G\text{ even},\quad a\text{ odd}.
\]
The case of a sole odd exponent has \(G=2\) available independently of rank. Define \(L=a+1\), \(P=1+q+\cdots+q^a\). There is an exact integer divisibility, not just a fixed-input local approximation:
\[
                 P/2\mid U+q .
\]
Indeed \(S(P/2)=Uq^a+1\) for \(S=\sigma(U)\). Multiply by \(q\) and use \(q^{a+1}\equiv1\bmod P\). In particular the odd part of every cyclotomic factor of \(P\) demands that \(-q\) be a \(G\)-th power modulo that output factor.

## An order sieve and a uniform dyadic tower

Let an odd prime \(\ell\) see \(q\) of exact order \(d>1\) dividing \(L\). Then \(\ell\mid P/2\). The order \(D(d)\) of \(-q\) is \(2d\) if \(d\) is odd, \(d/2\) if \(d\equiv2\bmod4\), and \(d\) if \(4\mid d\). In a cyclic group of order \(\ell-1\), an element of order \(D\) is a \(G\)-th power exactly when \(D\mid(\ell-1)/\gcd(\ell-1,G)\). Equivalently, for each prime \(p\mid D\) one needs \(v_p(\ell-1)\ge v_p(D)+v_p(G)\). Accounting also for \(d\mid\ell-1\), put
\[
 M(d,G)=\operatorname{lcm}\left(d,\ D(d)\prod_{p\mid D(d)}p^{v_p(G)}\right).
\]
Any residue \(q\) of exact order \(d\) is forbidden at \(\ell\equiv1\bmod d\) unless \(\ell\equiv1\bmod M(d,G)\). The order-one condition would involve primes dividing \(L\), so is not needed for this sieve.

In particular if \(2^{j+1}\mid L\), \(j\ge1\), all odd prime factors of \(q^{2^j}+1\) are \(1\bmod2^{j+1+k}\), where \(k=v_2(G)\). They have order exactly \(2^{j+1}\) for \(q\). Since the geometric factor has exactly one factor of two, its quotient by two is \(1\bmod2^{j+1+k}\). By LTE this implies
\[
                     q\equiv\pm1\pmod{2^{k+2}}.
\]
In particular when \(a\equiv3\bmod8\) and \(U\) is an odd square, the actual odd base can only be 1 or 7 modulo 8, and **every** prime divisor of \((q^2+1)/2\) must be 1 modulo 8. The latter is stronger than the former and is a condition on actual output prime factors, not a 2-adic root condition. For instance \(q=7,17,23,31,41,47\) all pass the base residue requirement, but their quadratic cyclotomic outputs have a prime 5 modulo 8, so none can occur at any odd height with \(4\mid a+1\) in this sole-odd-exponent family.

## Quantitative sparsity, independent of the even-cofactor rank

For fixed \(L,G\), the number of such prime bases \(q\le X\) is
\[
 O_{L,G}\!\left(\frac{X}{(\log X)^\kappa}\right),\qquad
 \kappa=1+\sum_{\substack{d\mid L\\ d>1}}
     \left(1-\frac{\varphi(d)}{\varphi(M(d,G))}\right).
\]
This is a necessary-candidate bound, not a count of solutions. Moreover for fixed \(L_0\mid L\) and \(G_0\mid G\) the same bound with \(L_0,G_0\) is **uniform over all compatible heights and all even cofactors**. In particular if \(2^\nu\mid a+1\), \(2^k\mid G\), for fixed \(\nu\ge2,k\ge1\), the uniform exponent is
\[
                  1+(\nu-1)(1-2^{-k}).
\]
Thus for an arbitrary odd square cofactor and any odd height \(a\equiv3\bmod4\), the prime base pool has size \(O(X/(\log X)^{3/2})\) with an absolute constant. The extra half exponent is from actual output factors, not from primeness or a bounded sample of low congruences.

**Sieve derivation.** For each sufficiently large prime \(\ell\) the number \(\rho(\ell)\) of forbidden residues is
\[
 1+\sum_{\substack{d\mid L\\d>1}}
    \varphi(d)\,\mathbf1_{\ell\equiv1\bmod d,\ \ell\not\equiv1\bmod M(d,G)}.
\]
Order classes are disjoint and the extra residue zero excludes multiples of \(\ell\), apart from a possible prime \(q=\ell\) which will be counted separately. The sum of \(\rho(\ell)/\ell\) up to \(z\) equals \(\kappa\log\log z+O_{L,G}(1)\) by Mertens in the fixed reduced progression classes. For a power of two \(d=2^{j+1}\) with \(j\ge1\), the totient ratio equals \(2^{-k}\).

For clarity, the standard upper sieve bound in this instance follows with a simple remainder estimate. Omit all primes up to a fixed cutoff chosen so \(\rho(\ell)\le\sqrt{\ell}\) for the others, possible because \(L\) is fixed. Sift by the remaining primes at most \(D=\lfloor X^{1/5}\rfloor\). Extend \(\rho\) multiplicatively to their squarefree products, put \(g(d)=\rho(d)/d\), and \(h(\ell)=g(\ell)/(1-g(\ell))\). With \(G_D=\sum_{d\le D}\mu^2(d)h(d)\) restricted to those primes, the upper Selberg quadratic weight gives \(X/G_D+O(D^3)\). One way to see the bound is to take \(\lambda_1=1\), all other \(\lambda_d\) supported at squarefree \(d\le D\). The main form diagonalizes as
\[
 \sum_{d,e}\lambda_d\lambda_e g([d,e])
   =\sum_k\frac{1}{h(k)}\left(\sum_{k\mid d}\lambda_d g(d)\right)^2.
\]
Set the inner sums to \(\mu(k)h(k)/G_D\) by Möbius inversion; the resulting weights have \(|\lambda_d|\le1\). Indeed their absolute value is
\[
 \frac{\prod_{\ell\mid d}(1+h(\ell))}{G_D}
   \sum_{\substack{m\le D/d\\(m,d)=1}}\mu^2(m)h(m)\le1,
\]
by expanding the product over divisors of \(d\). Counting classes in an interval costs at most \(\rho([d,e])\le D\) per pair, giving the error. The squared weight majorizes the count of integers avoiding all selected residue classes.

Finally let \(z=D^\epsilon\) with sufficiently small fixed \(\epsilon>0\) depending on the bound for \(\rho\). The Euler product \(\prod_{\ell\le z}(1+h(\ell))\) is comparable to \((\log D)^\kappa\). Under the product probability law giving a squarefree divisor weight proportional to \(h(d)\), the expected \(\log d\) is \(\sum_{\ell\le z}g(\ell)\log\ell=O_{L,G}(\log z)\). Chebyshev's prime bound gives this last estimate. Markov's inequality puts a positive fraction of that mass at \(d\le D\), proving \(G_D\gg_{L,G}(\log D)^\kappa\). Add the at most \(D\) excluded small prime candidates. This proves the bound without any prime distribution assumption beyond the fixed-progression Mertens theorem.

This global obstruction builds on the exact terminal and output-prime approaches of the teams, but is a sieve restriction and does not itself close the \(E=2\) lane or Erdős 470(i). Director derivation; Team Nonexistence independently confirmed the divisibility, orders, residue consequence and fixed-parameter dimension. [Exact order controls](check-cyclotomic-output.py).
