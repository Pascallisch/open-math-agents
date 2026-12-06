# Unconditional semiperfection in the long full-progression first crossings

Fix an even modulus \(M\ge2\), a deficient odd \(H>1\), and write \(I(H)=\sigma(H)/H\). Let \(N=HP\) be the first abundant prefix of the consecutive primes \(p\equiv1\pmod M\) starting at \(x\), with \(x\) beyond every prime factor of \(H\). Put
\[
 D_{\rm crit}=\left(\frac2{I(H)}\right)^{\varphi(M)}.
\]
**Theorem.** If \(D_{\rm crit}>2\), every sufficiently late first crossing in this family is semiperfect. For instance it holds for \(H=3,M=4\) since \(D_{\rm crit}=9/4\), and for any fixed deficient \(H\) it holds for all sufficiently large fixed even \(M\). Thresholds for \(x\) need not be effective and are not claimed uniform in \(H,M\).

### The prefix contains the supplier range

Fix \(D\) strictly between 2 and \(D_{\rm crit}\) and set \(Y=x^D\). For the fixed progression, partial summation of the prime number theorem gives
\[
 \sum_{x\le p\le Y,\ p\equiv1\ (M)}\frac1p
 =\frac{\log D}{\varphi(M)}+o(1),
\]
and the sum of reciprocal squares is \(o(1)\). Hence multiplying \(H\) by all eligible primes through \(Y\) has limiting abundancy index \(I(H)D^{1/\varphi(M)}<2\). The whole block through \(Y\) is therefore inside the deficient prefix for large \(x\).

### Most early primes divide the excess

For each prime \(r\equiv1\pmod M\) in \([2x,3x]\), find a supplier prime \(q\in(Y/2,Y]\) such that
\[
 q\equiv1\pmod M,\qquad q\equiv-1\pmod r.
\]
The Chinese remainder theorem specifies a single reduced residue \(a_r\pmod{Mr}\). The moduli \(Mr\) are distinct, \(\le3Mx\), and smaller than \(Y^{1/2}/\log^B Y\) for every fixed \(B\) eventually because \(D>2\).

Use Bombieri–Vinogradov for the Chebyshev prime-weight count \(\vartheta(t;m,a)=\sum_{p\le t,\,p\equiv a\ (m)}\log p\). For any fixed \(A\), the weighted prime errors over \(m\le3Mx\), maximized over reduced residue and endpoints up to \(Y\), sum to \(O_{A,M,D}(Y/\log^A Y)\). This follows from the usual \(\psi\) statement, since each modulus loses at most \(O(\sqrt Y\log^2Y)\) in prime powers, and \(x\sqrt Y\log^2Y=o(Y/\log^A Y)\). [Vaughan, The Bombieri–Vinogradov theorem, §1](https://personal.science.psu.edu/rcv4/Bombieri.pdf)

If there is no supplier, the count \(\vartheta(Y;Mr,a_r)-\vartheta(Y/2;Mr,a_r)\) vanishes, and the discrepancy from its main term \(Y/(2\varphi(Mr))\) is \(\gg_M Y/x\). The sum of both endpoint errors gives only \(O_{A,M,D}(x/\log^A x)\) failed primes \(r\). On the other hand there are \(\asymp_M x/\log x\) eligible \(r\). Thus \(\gg_M x/\log x\) distinct primes have suppliers. Both \(r\) and its supplier \(q\) occur before crossing. Since exterior primes occur to the first power, \(r\mid q+1\mid\sigma(N)\), and \(r\mid N\). The product of all these distinct \(r\)'s divides \(E=\sigma(N)-2N>0\). In particular,
\[
 E\ge\exp(c_{M,H}x)
\]
for some positive constant and sufficiently large \(x\). There is no requirement that different \(r\)'s have different supplier primes, because they contribute distinct prime factors to the common divisor.

The [polynomial fringe theorem](ap-crossing-low-excess.md) would require \(E=O_M(x^4/\log x)\) for a weird crossing, which contradicts this lower bound. This proves the theorem.

### The sparse-certificate obstruction is realized by semiperfect numbers

For any fixed deficient odd \(H>1\) and any fixed desired lower bound \(T\), choose a fixed power of two \(M=2^m>(T+2)H\) sufficiently large to satisfy \(D_{\rm crit}>2\). Let \(x\) increase far enough that the strict primitive first crossing occurs past at least \(m\) fresh primes. The theorem proves it semiperfect. But \(\sigma(N)\equiv0\pmod M\) and \(N\equiv H\pmod M\), so the sum of old parts of any proper-divisor excess certificate is \(\equiv M-2H\pmod M\), hence at least \(M-2H\). Each old part is at most \(H\), so the certificate needs more than \(T\) terms. Thus the unbounded sparse-certificate requirement is no longer conditional on certificates existing. The bounded-later-core countercontrol can likewise be chosen semiperfect, by taking a larger fixed \(M\) to meet any of its other finite thresholds.

This result excludes an explicit infinite family of strict primitive abundant candidates, of unbounded size and rank. It does not cover arbitrary choice of exterior primes, repeated exterior exponents, or the case \(D_{\rm crit}\le2\). No conclusion about the original unrestricted Erdős 470(i) follows without a way to replace the supply of primes guaranteed by the full progression.

Director's argument; the first-abundance specialist independently checked the analytic input, main terms, residue classes and exact common-divisor consequence. See [audit](supplier-audit.md) and [finite checks](check-ap-crossing.out).
