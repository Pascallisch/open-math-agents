# Exact excess two with a singleton supplier and at most two quotient primes

Suppose \(N=qH\) is odd, \(\sigma(N)=2N+2\), \(q\) is a prime not dividing \(H\), and
\(H=\prod_{i=1}^k p_i^{2a_i}>1\), where \(p_i+1\mid M=q+1\) for every \(i\).
Use \(m=\gcd(M,p_1+1,\ldots,p_k+1)\) and \(R=M/m\).
If \(\omega(R)\le2\), then necessarily
\[
 m=2,\qquad M=2^u3^v,\quad u\ge7,\quad v\ge3,\quad q\ge6911,
\]
and \(H\) contains all 11 primes
\[
 5,7,11,17,23,31,47,53,71,107,127
\]
and at least four other distinct prime bases. In particular no case with \(\omega(R)\le1\) is possible. All marked exponents in \(H\) are still allowed to vary.

## The two quotient factors and the dyadic gate

If \(m\ge6\), the [refined reciprocal-mass bound](shared-supplier-mass.md) gives
\[
 \log I(N)\le \frac{3}{6}+\frac{2(3/2)}{6\cdot4}=\frac58<\log2,
\]
using \(\sigma_{-1}(R)\le3\) and \(\sigma_{-2}(R)\le3/2\), maximized by completing geometric sums on the two least primes. Thus \(m\in\{2,4\}\). The exact equation at the singleton gives
\[
 M(2H-\sigma(H))=2(H-1).
\]
As \(H>1\) is an odd square, \(2H-\sigma(H)\) is odd and \(8\mid H-1\). So \(16\mid M\), \(R\) is even, and the at most two prime factors in \(R\) give \(M=2^u\) or \(M=2^u\ell^v\) with \(\ell\) odd prime. Any prime dividing \(M\) cannot divide \(N\): it already divides \(\sigma(N)\), so if it divides \(N\) it divides \(E=2\). In particular the odd prime \(\ell\) is absent.

## Eliminate all odd quotient primes except 3

If all input successors are powers of two, every possible saturation factor for \(p=2^a-1\) is
\[
 \frac{p}{p-1}=\frac{1-2^{-a}}{1-2^{1-a}},\qquad a\ge2.
\]
Their product over all \(2\le a\le u\) telescopes to \(2(1-2^{-u})<2\). For use alongside nonbinary factors a uniform sharper bound for all actual pure-binary prime factors is
\[
 P=\frac32\frac76\frac{31}{30}\frac{127}{126}\frac{1024}{1023}
   =\frac{8128}{4455}.
\]
The only prime lengths below 11 are \(2,3,5,7\); for the last factor, include all lengths \(a\ge11\) and telescope. If an actual pure-binary prime is known absent, its explicitly included factor can be deleted from this envelope.

The remaining shifted values are \(p=2^a\ell^c-1,\ a,c\ge1\). The upper product for these factors is \(1/(1-S)\) when their sum \(S\) of \(1/(2^a\ell^c-2)\) is bounded above by some \(S<1\). Indeed \(\prod(1+x)\le e^{\sum x}\le (1-\sum x)^{-1}\). The following uniform rational bounds all give \(P/(1-S)<2\) except where we explicitly use an improved pure-binary cap.

* If \(\ell\equiv2\pmod3\), the parity \(a+c\) must be odd. The geometric sum of \(1/(2^a\ell^c)\) then is \((\ell+2)/(3(\ell^2-1))\). The smallest possible \(2^a\ell^c\) is \(4\ell\), giving a correcting factor at most \(2\ell/(2\ell-1)\). For \(\ell\ge11\) this yields \(S\le(22/21)(13/360)\). At \(\ell=5\) delete \(p=49\) by subtracting \(1/50\) before applying the correcting factor \(10/9\), giving \(S\le139/1620\).
* If \(\ell\equiv1\pmod3\), then \(a\) is odd. For \(\ell\ge13\) the bound is \(S\le2\ell/[3(\ell-1)^2]\le26/432\). At \(\ell=7\), \(S\le14/108\), and now the pure-binary cap is \(P/(7/6)\), since 7 cannot divide \(N\). This also gives a product less than two.
* For \(\ell=3\) and \(m=4\), all \(a\ge2\), so the geometric sum is \(1/4\) and the correcting factor is at most \(6/5\). Thus \(S\le3/10\). The pure-binary cap is \(P/(3/2)\), since 3 cannot divide \(N\). The product is less than two.

Only \(\ell=3,m=2\) remains.

## Forced bases in the survivor

Each possible nonbinary prime is \(p=x-1\), \(x=2^a3^c\), \(a,c\ge1\). The exact total reciprocal weight of all such \(x\) is \(1/2\). Enumerate the finite grid \(\mathcal G=\{2^a3^c\le B:a,c\ge1\}\) for \(B=100000\), and use \(p/(p-1)\) only for the prime \(p=x-1\) in that grid. The remaining log factor is at most
\[
 S_B=\frac{B}{B-2}\left(\frac12-\sum_{x\in\mathcal G}\frac1x\right).
\]
Thus a certified cap on the saturation of the **entire** support is
\[
 U_*=\frac{P}{3/2}\frac{\displaystyle\prod_{\substack{x\in\mathcal G\\ x-1\ \text{prime}}}\frac{x-1}{x-2}}{1-S_B}<2.013173.
\]
Deleting the factor \(p/(p-1)\) from this bound gives a strict bound below two for each of the 11 asserted primes. Their factor occurs explicitly either in the grid or in the displayed pure-binary cap, so they must all divide \(N\). Since \(p_i+1\) and \(q+1\) divide \(M\), primes 127 and 107 already give \(2^7 3^3\mid M\). The smallest resulting candidate \(3455\) is composite; the next possible product \(M\ge6912\) gives \(q\ge6911\). All 11 primes are therefore receivers.

For the final rank assertion, the three smallest additional possible receivers are \(191,383,431\), as certified by the same finite grid and the pure-binary lengths through \(2^9-1\). Even including their saturated factors, the saturated product of the mandatory 11 multiplied by \(\frac{6911}{6910}\) for the maximal possible contribution of the supplier \(q\ge6911\) is strictly less than two. Thus a fourth additional receiver is necessary. The proof is uniform in the actual even heights. This retains an open \(2^u3^v\) branch rather than claiming complete nonexistence.

[Exact rational replay](check-supplier-gates.py) verifies the finite grid and all comparisons. [Independent audit](shared-supplier-mass-audit.md).
