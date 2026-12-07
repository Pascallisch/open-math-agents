# A fifth-root count for fixed-kernel exact excess

Fix an odd squarefree kernel \(R\), with \(N=Ru^2\). For either \(104\sigma(N)=105N+157\) in the E942 support or \(32\sigma(N)=35N-3\) with \((N,105)=1\), the number of exact inputs \(N\le X\) is
\[
 O_R\!\left(X^{1/5}\exp\{O(\log X/\log\log X)\}\right).
\]
The exponents, successor orders, rank and dominance status are unrestricted. This improves the first \(7/30\) window in the [detailed fixed-kernel argument](kernel-spacing.md). All its prefix, overlap, signed-terminal and gcd verifications remain applicable. The new step selects a divisor at a prescribed scale before bounding its distance to the adjacent divisor.

Work dyadically with \(Y/2<u\le Y\), and put \(Z=Y^{3/10}\). Recall the established prefix estimate \(q\le Lv^2\) at the first occurrence of \(q\), where \(v\) is the preceding product of prime occurrences of \(u\) and \(L=1+2R(B_0+|C|)\log_2Y\). The bound also holds at repetitions, where \(q\le v\). Write
\[
                         V=L^{1/5}Y^{2/5}.
\]
Every nonfinal occurrence \(q\) satisfies \(v q^2\le u\le Y\); combining with \(v\ge(q/L)^{1/2}\) gives \(q\le V\). Thus at most the final prime occurrence \(P\) exceeds \(V\); in that case its multiplicity is one. Retain the prefix \(W=u/P\) if this occurs, or \(W=u\) otherwise. For large \(Y\), an omitted \(P\) cannot divide the fixed \(R\).

If \(W<Z\), the final prime must have been omitted, since \(Y/2<u\). The signed exact terminal-divisor formula counts all such inputs using \(O(Y^{3/10+o(1)})\) possibilities. This uses the same positive rational deficit and exclusions of a zero divisor as the earlier proof.

If \(W\ge Z\), there exists an actual divisor of \(W\) satisfying
\[
                      Z\le d\le L^{2/3}Y^{2/5}.
\]
Indeed, if a prime of \(W\) is at least \(Z\), use it, since every retained prime is at most \(V\). Otherwise take the first occurrence \(p\) at which the growing product \(vp\) reaches \(Z\). Here \(v<Z\), \(p<Z\), and \(v\ge Z/p\). Every pair of consecutive divisors of \(v\) has ratio at most \((L^2v)^{1/3}\). To see this, at any occurrence \(r\) in \(v\) with preceding product \(s\), one has \(r\le Ls^2\) and \(rs\le v\). Therefore \((r/s)^3\le L^2v\), and the usual translate bound for sorted divisor logarithms applies. Let \(b\) be the least divisor of \(v\) at least \(Z/p\). Then
\[
 Z\le pb\le Z(L^2v)^{1/3}\le L^{2/3}Z^{4/3}=L^{2/3}Y^{2/5}.
\]
The product \(pb\) divides \(vp\) even when \(p\mid b\), as the chosen occurrence of \(p\) comes after the prefix \(v\).

Use this \(d\) in the primary Pollack–Pomerance argument, with the full power part \(e\) of \(u\) on the primes of \(d\). As detailed in the linked proof, the unitary modulus is \(M=\sigma(R_e e^2)\), where \(R_e\) is the part of \(R\) supported on \(e\). Count the \(Y/e^3\) terms over \(e\ge Y^{3/10}\) with at most \(\tau(e)\) choices of \(d\) for each. This costs \(Y^{1-6/10+o(1)}\). Count the endpoint terms over \(d\le L^{2/3}Y^{2/5}\) using Pollack's radical-lift bound for \(e\), at cost \(Y^{2/5+o(1)}\). Summing over \(Y\ll_R\sqrt X\) gives the claimed exponent. The count does not imply a deterministic running time at that exponent or a finite global upper bound. [Primary §3, equations (6)–(9)](https://math.dartmouth.edu/~carlp/pollack-pomerance-preprint.pdf#page=5) · [Primary radical-lift lemma](https://www.pollack-math.net/combined3.pdf#page=8)

A direct integer replay on every odd root from 3 through 50000 with dyadic caps and its literal least prefix guard exercises all three branches. The assembled divisor reused the newly appended prime in its earlier factor in 1,363 cases. [Program](kernel-fifth.py) · [Receipt](kernel-fifth.out)

## Dependence on a varying kernel

For these two fixed triples the preceding proof gives the uniform estimate
\[
 \#\{N\le X:\operatorname{ker}_{\rm sf}(N)=R,\ A\sigma(N)=B_0N+C,\
      \text{stated lane hypotheses}\}
 \ \ll (RX)^{1/5}\exp\{O(\log X/\log\log X)\}
\]
for **each prescribed** odd squarefree \(R\le X\). Here the squarefree kernel is the product of primes with odd exponent. To retain the dependence on \(R\), use \(Z=Y^{3/10}L^{-1/5}\) in the construction and keep the same \(V=L^{1/5}Y^{2/5}\). In the case \(Z<1\), the bound \(Y^{2/5}L^{2/5}\) already exceeds the total \(Y\) possible roots. Otherwise the chosen divisor lies between \(Z\) and \(\max(V,L^{2/3}Z^{4/3})\). Both the latter upper bound and \(Y/Z^2\) equal \(Y^{2/5}L^{2/5}\). If the removed prime \(P\) actually divides the prescribed \(R\), test the at most \(\omega(R)\) prime factors of \(R\) at each prefix \(W<Z\), since \(u=WP\). The other terminal cases use the same signed-divisor identity, uniformly as \(T\le X\). The modulus of every actual branch is at most \(X(1+\log X)\), and extraneous closures violating \(Re^2\le X\) may be dropped. The divisor and radical-lift estimates therefore have an absolute subpower factor in \(X\). With \(Y\le2\sqrt{X/R}\) and \(L\ll R\log(2X)\), summing dyadically gives the displayed estimate. Consequently the count over **all** kernels \(R\le K\) is \(\ll X^{1/5+o(1)}K^{6/5}\); for any fixed \(\epsilon>0\) this lies below the fourth-root exponent when \(K\le X^{1/24-\epsilon}\).
