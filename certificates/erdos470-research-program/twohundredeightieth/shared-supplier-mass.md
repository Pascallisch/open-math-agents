# Abundance constraints when one successor supplies many prime blocks

Let
\[
 N=Aq^b U,\qquad U=\prod_{i=1}^k p_i^{2a_i},\qquad
 M=q+1,\quad m=\gcd(M,p_1+1,\ldots,p_k+1),\quad R=M/m .
\]
Here \(A\) is odd and coprime to the distinct odd marked primes, \(b\) is positive odd, \(k\ge1\), \(a_i\ge1\), and \(p_i+1\mid q+1\) for each \(i\). Write \(E=\sigma(N)-2N>0\), \(I(X)=\sigma(X)/X\). There is no bound on \(k,b,a_i\) or on the rank or heights of \(A\).

## Exact congruences and a reciprocal-mass bound

The divisor \(M\mid\sigma(q^b)\) and \(q^b\equiv-1\pmod M\) give \(M\mid 2AU-E\). In particular
\[
 m\mid 2A-E,\qquad p_i+1\mid 2A(U/p_i^{2a_i})-E.
\]
If \(m>E\), either \(A=E/2\), or \(2A-E\) is a positive nonzero multiple of \(m\) and \(A\ge(m+E)/2\). In the latter case \(N\ge (m+E)(m-1)^{2k+1}/2\).

Let \(L(m)=\max(m/2,m-2)\) for even \(m\ge2\), and write \(\sigma_{-t}(R)=\sum_{d\mid R}d^{-t}\). Then
\[
 \log I(q^b U) \ \le\ \frac{\sigma_{-1}(R)}{L(m)}.
\]
If \(m>2\) it is also at most
\[
 \frac{\sigma_{-1}(R)}m+\frac{2\sigma_{-2}(R)}{m(m-2)}.
\]
To see both, put \(d_i=(p_i+1)/m\); these are distinct proper divisors of \(R\), since \(p_i\ne q\) and \(p_i+1\mid q+1\). The supplier itself uses the distinct index \(R\). Each log-index factor for prime \(p=md-1\) is at most \(1/(md-2)\). Its denominator is at least \(dL(m)\), using \(md\ge4\) and \(d\ge1\). For the sharper bound use
\[
 \frac1{md-2}=\frac1{md}+\frac2{md(md-2)}
 \le\frac1{md}+\frac2{m(m-2)d^2}.
\]
No index is counted twice. The small value \(m=2\) really occurs, for example at \(N=7\cdot11\cdot3^2\cdot5^2=17325\), excess 4038.

If \(A\) is deficient with \(\delta=2A-\sigma(A)>0\) then \(\log(2/I(A))\ge\delta/(2A)\). Abundance therefore forces
\[
 \frac{L(m)\delta}{2A}<\sigma_{-1}(R)\ll\log(\omega(R)+2)
\]
with an effective absolute constant. For the last inequality write \(s=\omega(R)\), \(y=(s+2)^2\), and bound \(\sigma_{-1}(R)\) by its Euler product. The at most \(s\) factors above \(y\) have logarithmic contribution \(O(s/y)=O(1)\). For the small-prime product an effective elementary Mertens bound \(\prod_{p\le y}(1-1/p)^{-1}\ll\log y\) suffices. It follows for example by comparing the product at 1 with the one at \(1+1/\log y\); the logarithm of the comparison is \(O((\log y)^{-1}\sum_{p\le y}\log p/p)=O(1)\) by the effective Chebyshev bound and partial summation, and the latter product is at most \(\zeta(1+1/\log y)\le1+\log y\).

Thus for fixed \(E\) in the resonance \(A=E/2\), if \(A\) is deficient, \(R\) must be doubly exponential in an effective positive multiple of \(m\) for all sufficiently large \(m\). Indeed \(\omega(R)+2>\exp(c_E m)\) and \(\log R\ge(\log2)\omega(R)\). This eliminates the large-\(m\) resonant branch when \(R\le \exp(\exp(o(m)))\), including any fixed polynomial envelope. If \(A\) is perfect at resonance, the exact equation makes \(\sigma(q^b U)-q^b U=1\), impossible for this composite marked product. If \(A\) is abundant, its positive excess scales by at least \(q^bU\), so fixed \(E\) bounds this product. These cases distinguish resonance from a general perfect cofactor.

For fixed \(E,A,C\), \(M\le m^C\) now gives an effective finite enumeration, without a prior height cap. The congruence bounds \(m\) unless resonant, and the preceding proof bounds it in the resonant deficient case, so \(M\) and every marked prime lie in a finite range. For each fixed support, there is an elementary exact-excess height recursion. Keep previously fixed powers and saturate all unfixed powers to their rational limits. If that index is at most two, there is no hit. Otherwise choose a common finite height \(B\) of all remaining powers at which their excess exceeds the target, which terminates by convergence of the index to a number above two. Every solution must have at least one of these heights below \(B\), since extension by divisibility only increases positive excess. Fix that height in every allowed way and recurse on fewer free powers. This yields no solution claim if \(A\) or the relation between \(M\) and \(m\) is unrestricted.

## A concrete exact-excess-two lane

[The accompanying arithmetic gate](two-output-excess-two.md) sets \(A=1,b=1,E=2\). If the shared quotient \(R\) has at most two distinct prime factors, the only surviving supplier output is \(q+1=2^u3^v\), with \(u\ge7,v\ge3\), \(m=2\), and at least 15 distinct even-height receivers. In particular the cases \(\omega(R)\le1\) are impossible. This is not a lower rank bound for all odd weird numbers or even all excess-two candidates.

Director's divisor-mass proof and strong short-menu consequences, building on [the donor construction](../twohundredseventyninth/donor-core-packing.md). [Independent audit](shared-supplier-mass-audit.md).
