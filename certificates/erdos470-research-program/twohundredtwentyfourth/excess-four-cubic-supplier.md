# A summable simultaneous prime sieve at excess four

Suppose an odd weird number has excess four and write it as \(N=q^a x^2\) with unique odd-exponent prime-power block \(q^a\). Let \(m=(a+1)/2\). The [paired character theorem](../twohundredtwentythird/excess-four-paired-characters.md) gives \(3\nmid N\), \(q\equiv1,13\pmod{48}\), and \((-2q/\ell)=1\) for every odd prime \(\ell\mid\sigma(N)\). Here and below the parentheses denote the Legendre symbol. The new sieve concerns \(3\nmid m\), including the entire \(q\equiv13\pmod{48}\) branch and the singleton branch.

Indeed, \(3\mid\sigma(N)=2N+4\) but \(\sigma(q^a)\) is a unit at three. Some even block \(p^{2b}\Vert x^2\) must therefore supply a factor three. A prime \(p\equiv-1\pmod3\) cannot do so, because its alternating sum of odd length is one. Hence \(p\equiv1\pmod3\) and \(3\mid2b+1\). In particular \(\Phi_3(p)=p^2+p+1\mid\sigma(N)\). For all primes \(\ell\mid\Phi_3(p)\) the above character condition is mandatory. Also \((2/\ell)=1\) for each odd prime \(\ell\mid q+1\), by the same condition with \(q\equiv-1\pmod\ell\).

Call \((q,p)\) admissible if the prime bases satisfy these two output conditions and \(q\equiv1,13\pmod{48}\). We may allow \(p=q\) and drop \(p\equiv1\pmod3\) in this definition without hurting the upper bounds. Thus admissibility is weaker than being present together in an odd weird number. No abundance, rank, prime balance or exponent-height condition is used in counting the pairs.

## Uniform simultaneous sieve

For a sieving prime \(\ell\ge17\), write \(e=1_{(2/\ell)=-1}\), \(c=1_{\ell\equiv1\ (3)}\). Forbid \(q=0\) or \(p=0\) modulo \(\ell\), a vertical line \(q=-1\) when \(e=1\), and, when \(c=1\), the two cubic roots \(p\) at each nonzero \(q\) for which \((-2q/\ell)=-1\). The count of forbidden pairs is exactly

\[
\nu(\ell)=2\ell-1+e(\ell-1)+c(\ell-1-2e).
\]

The coordinate axes account for the first term. Half the nonzero \(q\)'s give the forbidden character, and the vertical line belongs to that half precisely when \(e=1\). Thus \(\nu(\ell)/\ell^2=(2+e+c)/\ell+O(\ell^{-2})\). The prime classes counted by \(e\) and \(c\) each have harmonic density one half. Multiplying the local survivor densities through \(z\) therefore gives \(\ll(\log z)^{-3}\). This includes the primality restrictions on both coordinates.

For clarity, the needed upper-bound sieve is uniform even for very unequal boxes. On \([X,2X)\times[Y,2Y)\), CRT gives \(XYg(d)\) with error \(O(\nu(d)((X+Y)/d+1))\) for the classes forbidden at all primes dividing a squarefree \(d\), where \(g(d)=\nu(d)/d^2\). Take Selberg weights on squarefree \(d\le R\) supported on primes between 17 and \(z\), with \(R=\min(X,Y)^{1/16}\), \(z=R^\varepsilon\) and a sufficiently small absolute \(\varepsilon>0\). The minimized main-term factor is \(1/G(R)\), where

\[
G(R)=\sum_{d\le R}\mu^2(d)\prod_{\ell\mid d}\frac{g(\ell)}{1-g(\ell)}
\]

with that prime support. To see the main-term estimate, divide by the unrestricted product \(\prod(1-g(\ell))^{-1}\). The resulting ratio is the probability that the product of independently chosen primes, each included with probability \(g(\ell)\), does not exceed \(R\). Its expected log is \(O(\log z)\) since \(g(\ell)\le4/\ell\). Markov's inequality bounds the ratio below by \(1/2\) after decreasing \(\varepsilon\).

For the weights, write \(y_r=\sum_{d:r\mid d}\lambda_d g(d)\). The identity \(1/g(n)=\sum_{r\mid n}h(r)\), with \(h\) multiplicative and \(h(\ell)=(1-g(\ell))/g(\ell)\), diagonalizes the main-term quadratic form as \(\sum_r h(r)y_r^2\). Choose \(y_r=\mu(r)/(h(r)G(R))\) for the allowed \(r\le R\). Möbius inversion gives \(\lambda_1=1\) and bounds \(|\lambda_d|\) by \(1/(g(d)h(d))=\prod_{\ell\mid d}(1-g(\ell))^{-1}\le d\): after removing the contribution \(1/h(d)\), the restricted remaining sum is at most \(G(R)\). Since \([d_1,d_2]\le R^2\) and \(\nu(l)\le l^2\), all error terms total \(O((X+Y)R^6+R^8)\), a power saving relative to \(XY\) in \(\min(X,Y)\). Valid pairs have prime coordinates above \(z\), as required by the primality rows. Thus the absolute uniform box bound is

\[
\#\{(q,p)\text{ admissible}:X\le q<2X,\ Y\le p<2Y\}
 \ll \frac{XY}{(\log(2\min(X,Y)))^3}.
\]

## A uniform row bound controls even the extreme imbalances

Fix \(q\) and put \(\chi=\chi_{-8q}\), \(\psi=\chi_{-3}\). Both \(\chi\) and \(\chi\psi\) are real nonprincipal characters of moduli \(O(q)\). At every unramified output prime \(\ell\), the extra two forbidden classes for \(p\) occur on \(\psi(\ell)=1\), \(\chi(\ell)=-1\). The indicator is \((1+\psi(\ell)-\chi(\ell)-\chi(\ell)\psi(\ell))/4\). The ordinary prime harmonic sum and the bounded sum for the fixed \(\psi\) give

\[
\sum_{\substack{\ell\le z\\ \psi(\ell)=1,\ \chi(\ell)=-1}}\frac1\ell
\ \ge\ \tfrac14\log\log z-\tfrac12\log\log(2q)-O(1),
\]

with uniformly bounded corrections for 2, 3 and \(q\). Here is the elementary uniform input. For any real nonprincipal character \(\xi\) modulo \(M\) and \(s=1+1/\log z\), periodicity and partial summation give \(0<L(s,\xi)\ll\log(2M)\): the initial terms through \(M\) have that upper bound, the tail is \(O(1)\) because partial sums over full periods vanish, and the Euler product is positive. Taking logarithms gives an upper bound for \(\sum_\ell\xi(\ell)/\ell^s\). Replacing it by \(\sum_{\ell\le z}\xi(\ell)/\ell\) changes it by \(O(1)\) since \(\sum_{\ell\le z}(\log\ell)/\ell\ll\log z\) and \(\sum_{\ell>z}\ell^{-s}=O(1)\) by the Chebyshev upper bound. Only an upper bound on the moving-conductor \(L\)-values is needed.

The same one-dimensional sieve proof, with \(g(\ell)=(1+2\,1_{\rm bad})/\ell\) and CRT error \(O(\nu(d))\), gives
\[
\#\{p\in[Y,2Y):(q,p)\text{ admissible}\}\ll\min\left\{\frac{Y}{\log(2Y)},\frac{Y\log(2q)}{(\log(2Y))^{3/2}}\right\}.
\]

This uniformity in \(q\) is what permits a summation over independently moving bases. The fixed-\(q\) estimate with an unspecified conductor-dependent constant would not suffice.

## Total weighted mass

Put \(q\in[2^i,2^{i+1})\), \(p\in[2^j,2^{j+1})\) with \(i,j\ge1\). For a row at fixed \(q\), the contribution to \(\sum_p1/p\) in a prime shell is \(\ll\min(j^{-1},i j^{-3/2})\). Summing with a split at \(j=i^2\) gives \(O(1+\log i)\). The result of R223 for the \(q\)-sieve gives total weight \(\sum_q1/q\ll i^{-3/2}\) in its \(i\)-th shell. It follows that for each fixed \(r\ge1\), all \((q,p_1,\ldots,p_r)\) with each \((q,p_k)\) admissible have
\[
 \sum \frac{1}{q p_1\cdots p_r}<\infty.
\]
Allowing repetitions and order overcounts, so distinct marked primes are included. There is also an absolute tail bound for \(r=1\): the part with \(\max(q,p)>Z\) is \(O((\log(2Z))^{-1/4})\). More generally it is \(O_r((\log(2Z))^{-1/4}(1+\log\log(3Z))^{r-1})\) for fixed \(r\). To verify it, write \(J=\max(2,\lfloor\log_2 Z\rfloor)\). A marked row with \(j\ge J\) weighs \(O(i/\sqrt J)\) for \(i\le\sqrt J\), and \(O(1+\log(i^2/J))\) for \(i>\sqrt J\). The latter follows by splitting again at \(i^2\). Multiply by \(i^{-3/2}(1+\log i)^{r-1}\) and sum both ranges, for example by dyadic subdivision in \(i/\sqrt J\). The separate tail \(i\ge J\) contributes \(O_r(J^{-1/2}(1+\log J)^r)\), which is smaller. The reciprocal mass bounds do not require the simultaneous box bound.

The director derived the box and row sieves and the tuple tail. Team Nonexistence separately checked the compulsory cubic block, the exact local residue counts, the moving-conductor estimate and both tails. The modular replay checks the exact local counts, not the analytic estimates. These restrictions give a quantitatively sparse choice of a mandatory pair even when the primes are of unrelated size. They neither exclude all members of the branch nor bound the unmarked cofactor primes.
