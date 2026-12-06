# An exact 3-height bound in the excess-six equation

Let \(N=3^aM\) be odd, \(3\nmid M\), \(a\ge1\) and \(\sigma(N)=2N+6\). Put \(Q=3^a\), \(C=3\sigma(M)-4M\). Then
\[
 \sigma(M)=QC-12,\qquad 4M=(3Q-1)C-36.
\]
Both follow by substituting \(\sigma(Q)=(3Q-1)/2\) into \(\sigma(Q)\sigma(M)=2QM+6\). In particular \(C>0\). The following restrictions have no rank, size, or other input-height assumption.

1. If \(M\) is square, \(a\) is odd and \(C\equiv5\pmod{12}\).
2. If \(M\) is nonsquare, \(4\mid C\). If \(a\) is odd, then \(C\equiv4\pmod8\) and \(M\equiv7\pmod8\).
3. If \(a\) is even and \(8\mid C\), then \(C\equiv8\pmod{16}\), and precisely one prime of \(M\) has odd exponent. Its base is 3 modulo 8 and its exponent is 1 modulo 4.

Consequently \(C\ge4\), giving the unconditional bound
\[
             N\ge Q(3Q-10).
\]
With \(N\le10^{24}\), this already forces \(a\le24\). The bound still applies when \(5\mid M\), though such a solution is semiperfect.

## Derivation of the dyadic conditions

Since \(C\equiv\sigma(M)\pmod2\), odd \(C\) is equivalent to square \(M\). This forces odd \(a\), since otherwise \(\sigma(Q)\) and \(\sigma(M)\) would both be odd. As in [R334](../threehundredthirtyfourth/kernel-three-output-heights.md), write \(n=(a+1)/2\), \(D=(9^n-1)/8\). Exactly two factors of 2 in \(\sigma(N)\) force odd \(n\). Every odd prime in \(D\) is 1 modulo 4 because \(\sigma(N)=6(3^{a-1}M+1)\) and \(3^{a-1}M\) is square. Thus \(D\equiv1\pmod4\). This uses no exclusion of 5 from \(M\). Now \(M+9=2DC\) is 2 modulo 8, so \(C\equiv1\pmod4\). The second normalized identity gives \(C\equiv-M\equiv2\pmod3\). Hence \(C\equiv5\pmod{12}\).

For even \(a\), \(3Q-1\equiv2\pmod8\), whereas \(4M+36\equiv0\pmod8\), so \(4\mid C\). For odd \(a\) and nonsquare \(M\), if \(C\equiv2\pmod4\) then \(M\equiv3\pmod4\) from the second identity, while \(\sigma(M)\equiv2\pmod4\) from the first. This is impossible. In general, for an odd prime at odd exponent, its local sum has 2-valuation 1 only if the base and exponent are both 1 modulo 4. If \(\sigma(M)\) has valuation 1, there is exactly one odd-exponent base and it is 1 modulo 4, forcing \(M\equiv1\pmod4\).

If \(8\mid C\), then \(\sigma(M)\equiv4\pmod8\). Necessarily \(M\not\equiv7\pmod8\): if there are two marked bases, each has valuation one, and their product is 1 modulo 4. If there is just one, it would be 7 modulo 8 and thus supply at least three factors of 2. Three or more marked bases also give at least three factors of 2. When \(a\) is odd, \(M=(3Q-1)(C/4)-9\equiv7\pmod8\) for all multiples of 4 in \(C\), so \(8\nmid C\). When \(a\) is even, the same obstruction excludes \(16\mid C\), and \(C\equiv8\pmod{16}\) instead gives \(M\equiv3\pmod8\). The valuation-two argument forces a unique odd-height base \(q\equiv3\pmod8\), and the valuation is precisely two only if its exponent is 1 modulo 4.

## Synthesis with the previously verified square-core floor

For odd \(a\) and \(C\equiv12\pmod{16}\), \(\sigma(M)=4(Q(C/4)-3)\) has valuation 3 and \(M\equiv7\pmod8\). Three marked bases would each supply just one factor of 2 and make \(M\equiv1\pmod4\). One marked base must be 7 modulo 16; with two marked bases, one is 3 modulo 8 and supplies two factors, while the other is 5 modulo 8 and supplies one. In all these cases the marked heights are 1 modulo 4. Counting the odd 3-height, there are at most three marked bases in \(N\). By [R326](../threehundredtwentysixth/three-power-completion.md), if \(5\nmid N\), the square cofactor after removing the full odd-exponent blocks is greater than \(10^{16}\). Thus in this normalized class \(N>7Q\cdot10^{16}\) and when there are two marks in \(M\) the 7 improves to \(11\cdot13=143\). For even \(a\) and \(8\mid C\), the unique marked base of \(M\) is at least 11 in the 5-free family; the same square-core theorem gives \(N>11Q\cdot10^{16}\). These transfers cover entire height residue classes without truncating their prime support.

## Exact finite application

For \(N\le10^{24}\) and \(a\ge18\), the square branch is absent by [the R334 bound](../threehundredthirtyfourth/kernel-three-output-heights.md). Thus \(C=4c\) and \(M=(3Q-1)c-9\) for a positive integer
\[
 c\le \left\lfloor \frac{\lfloor10^{24}/Q\rfloor+9}{3Q-1}\right\rfloor .
\]
For odd \(a\), \(c\) is odd. This is an exact finite search in a normalized coefficient, not a raw scan through the candidate integers. At the seven heights 18 through 24, [the Python traversal](normalized-height.py) checks 2,373,501 values of \(c\). It first removes multiples of 5 and 3, then strips primes below 53 to give small-block divisor sum \(V\) and cofactor \(T\). With \(r\) the integer floor of \(\log_{53}T\), a necessary inequality is \(V T (53/52)^r\ge QC-12\): at most \(r\) remaining distinct bases fit, and each local abundancy is at most \(53/52\). Another necessary test is \(V\mid QC-12\). It exactly factors the 2,174 remaining cofactors, validates the factorization by reconstruction and deterministic 64-bit Miller–Rabin, and compares the literal divisor sum to the target. No equality occurs. Thus this high-3 branch of the bounded search is closed. This is independent of the running native deficient-prefix recursion.

## Independent replay of two large bases

Independently of the preceding heights, if \(9\mid N\le10^{24}\) and there are at least two input bases at least \(10^6\), write \(N=A L\) separating all of those bases into \(L\). Then \(9\mid A\le10^{12}\), and there are at most three large bases. Strict primitivity and the abundance factors give
\[
    2(1-10^{-6})^3 < \sigma(A)/A < 2.
\]
Also \(\gcd(A,\sigma(A))\mid3\), since \(\sigma(A)\mid 2N+6\) and \(A\mid N\) with \(5\nmid N\), \(N\) odd and \(9\mid N\). The [independent Python tree](nine-independent-shell.py) traverses the possible smaller input cores with their exact geometric sums, bounding each unvisited suffix by the product of the smallest affordable bases' full limiting abundancies. The bound grows with the number of bases and is maximized by the smallest bases. This exactly checks the relaxed shell, yielding the same two cores as R334. Both cores exceed \(10^6\), so there can only be two large primes and both exponents are one. For \(D_A=2A-\sigma(A)>0\),
\[
  (D_A p-\sigma(A))(D_A q-\sigma(A))=2A\sigma(A)-6D_A.
\]
The factors on the left are positive by strict deficiency of \(Ap,Aq\). The independent proof checks the stored recursive primality certificates, reconstructs each complete integer factorization and tests every shorter divisor. There are 18 each and no ordered pair. This checks both the shell enumeration and the terminal arithmetic independently. It does not close the remaining native tree with at most one large base and \(2\le a\le17\).

## Credit and scope

The director derived the normalization, dyadic refinements, R326 transfer and the two exact reconstructions. Team Nonexistence independently checked the main congruences and height bound. R334's existence construction antecedent and computational ingredients retain their credits. The result is not a general nonexistence proof.
