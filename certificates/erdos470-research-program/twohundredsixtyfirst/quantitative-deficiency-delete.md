# Uniform tail, height and square-sieve bounds from a deficient core

The signed deficiency identity of [R251](../twohundredfiftyfirst/exact-repeated-terminal.md) also bounds the entire complement of a large deficient **unitary** divisor. Its combination with the square curve of [R260](../twohundredsixtieth/polynomial-deficient-deletion.md) gives the following restrictions.

1. Let \(N=M r^a\) with \(r\) an odd fresh prime, \(a\ge2\), and \(M\) deficient with deficiency \(d=2M-\sigma(M)\). Write \(E=\sigma(N)-2N\), of either sign, and \(B=d+|E|\). Then
   \[
   B\ge N^{(a-1)/(2a)} .
   \]
   This bounds the final number, at arbitrary rank and uniformly over all positive repeated heights.
2. For any fixed \(K>0\), on each of the three R258 lattices \(t=c+25n\), amongst integers \(0\le n\le X\) the number of exact cores \(H(t)\) allowing a full prime-power deletion of deficiency \(d\le D\), for \(1\le D\le X^K\), is
   \[
   O_K\bigl(\min(X,D\sqrt X\log(2X))\bigr).
   \]
   If \(D\le X^{1/2-\eta}\), this is a power-saving in the number of parameter values. The statement does not require either of the terminal polynomials to be prime. For fixed \(D\), R260 gives the stronger qualitative result of finitely many such parameters. The count here serves the **growing** deficiency window, not a replacement for Siegel. There is still no exclusion of all deletions or of the witness family.
3. Let \(N=MT\) with \(\gcd(M,T)=1\), \(T>1\) and \(M\) deficient. Write \(d=2M-\sigma(M)>0\), \(E=\sigma(N)-2N\), and \(k=\Omega(T)\), counting multiplicities. Then
   \[
   M^{k+1}\le\left(d+\frac{\max(E,0)}{T}\right)^k N .
   \]
   Thus a deficient \(N\) with a unitary divisor \(M>d^{2/3}N^{1/3}\) has **prime** quotient \(T\), regardless of how many prime factors occur in \(N\). For the polynomial cores, the singleton square sieve therefore controls every such large unitary deletion with \(d\le D\). No claim is made for a divisor sharing primes with its quotient.

## A large unitary core bounds the whole complement

The largest proper divisor of \(T\) is \(T/P^-(T)\), where \(P^-(T)\) is its least prime factor. If \(k=\Omega(T)\), then \(P^-(T)^k\le T\), so \(u=\sigma(T)-T\ge T^{1-1/k}\). Multiplicativity at the unitary split gives
\[
(2M-d)u=dT+E .
\]
Let \(\Delta=d+\max(E,0)/T\). Then \(2M\le d+\Delta T^{1/k}\le2\Delta T^{1/k}\). Raising to the \(k\)-th power and multiplying by \(M\) proves the asserted bound. For \(E\le0\), if \(k\ge2\) the same argument directly gives \(M\le d\sqrt T\) and hence \(M^3\le d^2N\). Thus the strict inequality in (3) removes **all** nonprime complements, including repeated prime powers. This generalizes the usual one-prime-power identity to a conditional reduction on the entire complement, without assuming that the core itself is a first-abundance prefix.

For arbitrary excess, the size hypotheses \(M\ge N^\alpha\) and \(\Delta\le N^\beta\) for \(\alpha>\beta\) give the explicit bound
\[
k\le\frac{1-\alpha}{\alpha-\beta}.
\]
This identifies the extra input needed to turn a near-abundant **unitary** prefix into a bounded-tail argument for a least odd weird number. Mere convergence \(\sigma(M)/M\to2\) does not give the power-sized separation \(\alpha>\beta\).

## General repeated-height restriction

Put \(s=\sigma(r^{a-1})\), and use multiplicativity to obtain \((2M-rd)s=d+E\). The right side is nonzero: otherwise \(2M=rd\) would violate freshness of odd \(r\). Thus \(r^{a-1}\le s\le B\), and writing \(j=(d+E)/s\) gives
\[
M=(rd+j)/2\le rB,qquad r^a\le rs.
\]
Consequently \(N\le r^2 B s\le B^{2+2/(a-1)}\). In the polynomial family of exact deficiency ten, \(B=d+10\) and \(H(c+25n)\asymp n^7\) for large \(n\). On a dyadic parameter range \(X\le n\le2X\), any repeated deletion therefore forces \(d+10\gg X^{7/4}\), independently of its height. In particular small-deletion windows only have singleton deletions at sufficiently large dyadic parameters.

Alternatively, for an exact core of deficit ten, fixed \(r,a\) permits only \(d=10+ks\) with \(k\ne0\). The number of such \(d\le D\) is at most \(O((D+10)/s)\). For each \((r,a,d)\) the integer \(M\) is uniquely determined, and positive-parameter \(H(t)\) is strictly increasing. Summing
\[
\sum_{a\ge2}\frac1{\sigma(r^{a-1})}\le\frac1{r-1}
\]
over primes \(r\le D+10\) gives only \(O((D+10)\log\log(3D+30))\) possible parameters from repeated deletions, even without a parameter-size restriction.

## Uniform square sieve on singleton deletions

If \(a=1\), the positive square test is
\[
F_d(n)=8dH(c+25n)+(10-d)^2=(4M+10-d)^2.
\]
For each \(d>0\), \(F_d\) has **integer coefficients**, degree seven and no repeated roots over \(\mathbb Q\), by the exact resultant sign of R260. Its coefficients are polynomially bounded in \(d+1\). Hence the nonzero product of its leading coefficient and discriminant has size polynomial in \(d+1\) too. Use sieve primes \(\ell\in[Z,2Z]\) with \(Z\asymp\sqrt X\), omitting 2 and those dividing that product. For \(d\le X^K\) this omits \(O_K(1)\) primes, by taking logarithms; the retained set has size \(L\gg Z/\log Z\).

For \(0\le n\le X\), \(F_d(n)>0\) and \(F_d(n)\ll_K X^{O_K(1)}\), uniformly in the range of \(d\). A nonzero square value is divisible by at most \(O_K(1)\) sieve primes, so the sum of its Legendre symbols over the retained primes is at least \(L/2\) for sufficiently large \(X\). Thus the number of square values is bounded by
\[
\frac4{L^2}\sum_{0\le n\le X}\left|\sum_{\ell}\left(\frac{F_d(n)}\ell\right)\right|^2.
\]
For the diagonal prime pairs use \(O(XL)\). For two distinct sieve primes, put \(m=\ell_1\ell_2\asymp Z^2\). The product character is periodic of period \(m\). Its complete Fourier transform, with no normalization, is uniformly \(O(\sqrt m)\): the CRT factors it into the two complete character sums with linear additive twists, and the Weil bound applies to the squarefree positive-degree polynomial at each retained prime. For zero additive frequency the same conclusion follows from the untwisted multiplicative bound.

An interval of length at most \(m\) has the sum of the absolute values of its unnormalized Fourier coefficients \(O(m\log(2m))\), by the geometric-series bound (so its completed character sum is \(O(\sqrt m\log(2m))\)). Full periods contribute \(O(X/\sqrt m)\). Thus each off-diagonal correlation is \(O(X/Z+Z\log(2Z))\). Expanding the square yields
\[
O_K\bigl(X/L+X/Z+Z\log(2Z)\bigr)=O_K(\sqrt X\log(2X)).
\]
Now sum over positive integer \(d\le D\) and add the repeated-deletion count. The trivial bound \(O(X)\) gives the stated cap. The argument does not assume independence of symbols at different primes. Qualifying squares need not yield a divisor-sum solution, so the square test is used only in the necessary direction.

For practical reconstruction, if the square is \(y^2\) with \(y=4M+10-d>0\), then
\[
M=(y+d-10)/4,\qquad r=(y+10-d)/(2d).
\]
These give an exact candidate for a singleton deletion. Correct integrality, positivity, freshness, primality and \(\sigma(M)=2M-d\) must still be verified before inferring \(\sigma(H)=2H-10\). The [small exact control](check-deletion-sieve.py) keeps square tests separate from permissive modular residues. The analytical bounds are not claims from its finite run.

Director's signed and unitary factorization bounds and uniform square sieve. The [First-Abundance specialist independently checked](polynomial-deletion-square-sieve-audit.md) the analytical bounds, height ranges and the distinction between unitary and arbitrary divisors.
