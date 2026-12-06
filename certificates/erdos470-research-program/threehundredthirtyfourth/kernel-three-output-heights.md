# Kernel 3 at excess six: restrictions at arbitrary rank and height

Let \(N\) be odd with \(\sigma(N)=2N+6\) and \(5\nmid N\). In this class every solution is weird: the proper divisors ≤6 are at most 1 and 3, and cannot represent excess 6. Every proper divisor of such an \(N\) is deficient. Indeed, if \(p^a\parallel N\) and \(M=N/p^a\), then
\[
6=p(\sigma(N/p)-2N/p)+\sigma(M).
\]
For \(p\ge7\) an abundant predecessor is impossible. For \(p=3\) it would force \(\sigma(M)\le3\), hence \(M=1\), which is impossible for an abundant power of 3. A perfect predecessor would make \(N\) semiperfect by scaling a divisor representation. Monotonicity of the abundancy ratio handles all smaller divisors.

## Squarefree kernel 3

Write \(N=3^a h^2\) with \(a\) odd and \((h,30)=1\), and put \(K=3^{(a-1)/2}h\). Then
\[
\sigma(N)=6(K^2+1).
\]
In particular the output has exactly one factor 3 and every odd output prime other than 3 is 1 modulo 4, by the order of \(K\) modulo any odd prime dividing \(K^2+1\). Also \(v_2(\sigma(N))=2\) since \(K\) is odd. All local sums of the even exponents of \(h^2\) are odd. Setting \(n=(a+1)/2\), the sum at 3 has 2-valuation \(2+v_2(n)\), since \(\sigma(3^a)=(9^n-1)/2\) and LTE gives \(v_2(9^n-1)=3+v_2(n)\). Thus \(n\) is odd.

For every \(m\mid n\), \((3^m+1)/4\) is an odd integer coprime to 3 dividing \(\sigma(3^a)\). It must be 1 modulo 4, whereas it is 3 modulo 4 if \(m\equiv3\pmod4\), by reduction modulo 16. Thus every prime factor of \(n\) is 1 modulo 4. Also \(5\nmid n\), since \(\sigma(3^4)=121\) would divide \(\sigma(3^a)\), which cannot have 11 as an output. Among these permitted \(n<73\), the only possibilities are 1, 13, 17, 29, 37, 41, 53, 61. The last six are excluded respectively by the primes 103, 59, 18427, 83, 107, 367. Each is 3 modulo 4, differs from 3, and divides \(3^{2n}-1\), as checked by trial primality and modular powering. This proves \(a=1,25\) or \(a\ge145\).

There is exactly one prime power \(p^e\parallel h^2\) whose divisor sum is divisible by 3. With \(e\) even, the carrier must have \(p\equiv1\pmod3\) and \(3\Vert e+1\). If \(p\equiv3\pmod4\) then \(\sigma(p^e)\equiv1\pmod4\) by pairwise cancellation, so it cannot contain the lone factor 3 with every other prime 1 modulo 4. Thus the carrier base is 1 modulo 12. For every base \(p\equiv1\pmod4\), the same output argument applied to \(\sigma(p^{d-1})\) for \(d\mid e+1\) shows that every prime factor of \((e+1)/3^{v_3(e+1)}\) is 1 modulo 4. At the carrier this means \(e\equiv2\pmod{12}\), and at a noncarrier with base 1 modulo 4 it means \(e\equiv0\pmod4\). These are restrictions on heights even when \(h\) is not squarefree.

## An explicit bound for the repeated-3 case

Let \(Q=3^a\), \(D=(3Q-1)/8\). Now \(\sigma(3^a)=4D\) and \(4D\sigma(h^2)=2Qh^2+6\). Reducing modulo \(D\) and multiplying by 3 gives \(h^2\equiv-9\pmod D\). By binomial expansion \(D\equiv n\pmod8\), and \(n\equiv1\pmod4\), hence the odd number \(D\) is either 1 or 5 modulo 8. It follows that the positive integer \(H=(h^2+9)/D\) is 2 modulo 8. Also \(D\equiv1\pmod3\), so \(H\equiv1\pmod3\). Thus \(H\ge10\) and \(N\ge Q(15Q-41)/4\). In particular the branch \(a\ge145\) exceeds the bound below.

For \(a=25\), \(D=797161\cdot398581=317733228541\), with both factors prime. The four CRT classes for \(h\) are 29252977515, 94813971881, 222919256660, 288480251026 modulo \(D\). The smallest positive possible \(h\) coprime to 30 is 94813971881. Every solution with kernel 3 and \(9\mid N\) therefore obeys
\[
N\ge 7616861315693029834482431362474323.
\]
The bound says nothing about \(a=1\), other squarefree kernels, or other excesses. The CRT classes are necessary conditions, not candidates certified as solutions.

## Inverting the 3-height without the square hypothesis

For any same-excess \(N=3^a M\), \(3\nmid M\), the exact identity is
\[
3^a(3\sigma(M)-4M)=\sigma(M)+12.
\]
The left parenthetical factor is positive and coprime to 3. Thus a fixed cofactor permits at most one exponent, namely \(v_3(\sigma(M)+12)\), and if \(a\ge2\) then \(\sigma(M)/3\equiv-4\pmod{3^{a-1}}\). The converse requires the entire displayed identity, not just this congruence.

## Provenance and verification

Team Existence's squarefree-cofactor construction led to this extension. The director derived the squarefree-kernel output restriction, residue refinement and 3-height inverse. Team Nonexistence independently audited the argument and amplified its height constraints. The companion replay performs trial primality, finite modular powering, explicit root and CRT checks. The target Erdős 470(i) remains open.
