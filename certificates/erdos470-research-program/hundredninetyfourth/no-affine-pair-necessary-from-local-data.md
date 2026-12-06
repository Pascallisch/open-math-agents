# Finite residue data do not force a simple relation between two fresh primes

This gives a limitation of combining the all-slope D8/312 result with only finite local conditions and relative abundancy. The exact deficiency equation is still needed. It does not refute the proposed construction at exact deficiency eight, or supply a witness.

## A sparse set of smaller endpoints

Fix \(\eta>0\), and for sufficiently large \(p\) put
\[
h(p)=\frac{\sqrt{\log p}}{(\log\log p)^{1+\eta}}.
\]
Call a prime \(p\) bad if some prime \(r>p\) satisfies \(cr=ap+b\) with positive integers \(a,c\le h(p)\) and integer \(|b|\le h(p)\). Then
\[
\sum_{p\ {\rm bad}}\frac1p<\infty.
\]
In particular each fixed reduced residue class still contains a set of good primes with divergent reciprocal sum. The weaker cutoff \(h(p)=(\log p)^\delta\) for any \(0<\delta<1/2\) follows as well.

### Uniform sieve for one relation

On \(X\le p<2X\) let \(H\) denote an upper bound for \(h(p)\) on that interval, asymptotic to \(h(X)\). It is enough to take the union over **reduced** triples, dividing \(a,b,c\) by \(\gcd(a,c)\) when it divides \(b\); otherwise there are no solutions. If \(b=0\), sufficiently large distinct primes are impossible because \(p\mid c r\) would imply \(p\mid c\). For a nonzero \(b\) and \(\gcd(a,c)=1\), write
\[
p=p_0+ck,\qquad r=r_0+ak,\qquad c r_0-a p_0=b.
\]
The admissible \(k\) lie in an interval of length \(O(X/c)\). For any prime \(\ell\nmid 2abc\), the two residue roots of these linear forms are distinct, since their determinant is \(b\). When \(\ell\le Q=\lfloor\sqrt{X/c}\rfloor\), actual primes \(r>p\ge X\) are larger than \(\ell\), so both root classes are forbidden.

The additive large sieve yields at most \(O(X/(cJ(Q)))\) survivors, where the denominator is the sum over squarefree \(d\le Q\) with all prime factors good of \(\prod_{\ell\mid d}2/(\ell-2)\), including \(d=1\). For clarity, this version follows by choosing on residues mod \(\ell\) the mean-zero function equal to \(1\) off the two forbidden classes and equal to \(-(\ell-2)/2\) on them. Its squared \(L^2\) norm for normalized counting measure is \((\ell-2)/2\). Products across \(\ell\mid d\) have only primitive Fourier frequencies mod \(d\) and equal 1 on the surviving integers. Cauchy–Schwarz thus puts at least the square of the survivor count times \(\prod_{\ell\mid d}2/(\ell-2)\) into those frequencies. Summing over \(d\le Q\), the additive large sieve at spacing \(1/Q^2\) has numerator \(O(X/c+Q^2)=O(X/c)\), giving the claimed bound.

### A lower bound on the denominator and summability

Restrict to squarefree \(d\) with all factors good and at most \(z=Q^\theta\), where \(\theta>0\) is a sufficiently small fixed number. On all such \(d\), before imposing \(d\le Q\), use weights \(2^{\omega(d)}/d\). Their total is the Euler product \(\prod_{\ell\le z,\ {\rm good}}(1+2/\ell)\). Under the normalized weights, the mean of \(\log d\) is
\[
\sum_{\ell\le z,\ {\rm good}}\frac{2\log\ell}{\ell+2}\ll\log z,
\]
by the elementary Chebyshev bound. Choose \(\theta\) so that the mean is at most \(\frac12\log Q\). Markov's inequality leaves at least half the weight at \(d\le Q\), where each factor \(2/(\ell-2)\) is at least \(2/\ell\).

The unrestricted product is \(\gg(\log z)^2\) by Mertens. With \(M_0=|2abc|\), removing its prime divisors costs at most a factor \(O((1+\log\log(M_0+3))^2)\). To see the latter bound directly, split at \(\max(2,\log M_0)\): the small-prime product is bounded by Mertens, and the sum of reciprocals of the other prime divisors is \(O(1)\) using their number at most \(\log M_0/\log 2\). Uniformly \(M_0\le2H^3\) and \(\log Q\asymp\log X\). Consequently
\[
J(Q)\gg\frac{\log^2 X}{(1+\log\log\log X)^2}.
\]

For each reduced modulus \(c\), there are \(O(H^2)\) choices of \(a,b\). Summing the per-relation estimate with its factor \(1/c\), the count of bad primes in this dyadic shell is
\[
O\left(\frac{X H^2(1+\log H)(1+\log\log\log X)^2}{\log^2 X}\right).
\]
Dividing by \(X\) bounds its reciprocal mass. At \(X=2^j\) and the given height it is \(O((1+\log\log j)^2/[j(\log j)^{1+2\eta}])\), which is summable. This proves the assertion. The reciprocal sum of all primes in each fixed reduced progression diverges, and deleting a set of finite reciprocal sum cannot alter that.

## Strengthening the near-D8 controls

Retain the actual seed \(B=9\cdot313\cdot17047^4\cdot2159636974787^2\) and use only fresh marked \(312\)th powers. Fix any requested precision for the D8 deficit congruence and any finite set of sieving primes for the six exterior forms in the [published transfer](../hundredeightyfourth/six-form-transfer.md). Combine them into its local modulus. The earlier proof realizes the finite local word by choosing primes in finitely many reduced progressions. Choose these primes **good** and arbitrarily large instead. This is possible by the divergence assertion in each required progression, and does not alter the local word.

Primes in the identity progression \(-1\) at the combined precision have both coordinates \(p^{312}\) and \(1+p+\cdots+p^{312}\) equal to 1 locally. Their good subset also has divergent reciprocal sum. The index increments of their \(312\)th powers can be made individually as small as desired, and their successive product diverges. Choose the local word and any finite number of initial identity primes so large that this finite prefix is still below abundance by a fixed margin. In particular two distinct good identity primes \(q,r\) can be designated in this prefix. Further identity primes can make \(U/(qr)^{312}\), where \(C=U(qr)^{312}\), exceed any assigned size without spoiling the starting margin. They can also ensure any desired minimum number of fresh prime bases.

Take first crossings of narrow thresholds just below or just above 2, with every step small enough that the final index stays strictly in the selected interval. To guarantee failure of **exact** D8 on the deficient side, choose the interval a positive distance below 2 and the initial size greater than 8 divided by that distance. The abundant side automatically has the opposite signed deficit. In both cases the relative index can be arbitrarily close to 2, and the entire input support consists of good primes, so not one marked pair has an affine relation of the stated small height. Good here concerns every larger prime, not only the previously chosen or eventually used ones.

For any fixed precision these are actual integers obeying the prescribed local congruences and passing all six finite gates. They need not obey the **exact** output-prime constraints at all primes, and do not satisfy exact deficiency eight. In particular the slow moving height window of the [joint effective estimate](../hundredninetythird/affine-pairs-all-slopes.md) is far below this avoidance cutoff: obtaining all that local data and arbitrary relative accuracy cannot force a pair in that window, or an upper bound on the joint cofactor ratio in these controls.

Director: sieve and proof of summability, including the reduced-modulus harmonic improvement. Team Nonexistence independently checked the uniform large-sieve mechanism and coefficient summation. Team Existence independently checked the construction and the distinction between exact deficit and any fixed precision. The published finite local six-form theorem is an input, not re-proved here.
