# Abundance does not force the restricted-count startup at a fixed core

The [restricted-residue theorem](restricted-residue-shell.md) makes a conditional semiperfection argument with no bound on rank or global prime spread. Its sufficient residue-count test cannot be forced by abundance alone, even at an actual strict first crossing, if the old core is fixed. The distinction matters: the sufficient count bound can fail even when the actual residues offer a better representation.

Fix any odd deficient \(H>1\) with a qualifying proper-divisor center of span \(B=s-2g\ge0\). Set \(K=2B+2\). Starting sufficiently far out among the odd primes, select greedily one prime at a time, keeping the next prime that lies at least \(K\) above the preceding selection. All the selected primes are fresh to \(H\), and their consecutive gaps are at least \(K\). They still have divergent reciprocal sum: each selected prime \(r\) accounts for at most \(K\) original primes in \([r,r+K)\), with reciprocals no larger than \(1/r\). Those blocks contain all the original primes from the start. Consequently the squarefree products of successive selected primes have unbounded abundancy index.

One can obtain a **strictly primitive abundant** example, not just an abundant multiple. Put \(c=\min_{\ell\mid H,\ \ell\ {\rm prime}} I(H)/I(H/\ell)>1\). Choose the start so that every selected prime \(r\) has \(I(H)(1+1/r)<2\) and \(1+1/r<c\). Take the first prefix product of selected primes which, when multiplied by \(H\), has index at least two. It has at least two fresh singleton prime factors, so its divisor sum is divisible by four and it cannot be an odd perfect number. It is therefore abundant. Removing its largest new prime gives the preceding deficient prefix; removing any smaller fresh prime from it reduces the index at least as much. Removing any one old prime divisor of \(H\) reduces its index by a factor at least \(c\), while its index is strictly below \(2(1+1/r_{\max})<2c\). Every proper divisor divides one of these deficient prime-direction predecessors. Thus this is an actual strict first crossing from the fixed core.

Now choose any exterior anchor \(p\) and any subset \(q_1<\cdots<q_n\) of the other fresh primes for a fixed-cardinality startup. If \(U_k\) and \(L_k\) are the top and bottom \(k\)-sums, then
\[
U_k-L_k=\sum_{j=1}^k(q_{n-k+j}-q_j)\ \ge\ Kk(n-k).
\]
The sufficient Dias da Silva–Hamidoune budget \(k(n-k)+B+1\ge p\) would force the putative startup width to be at most
\[
(p+1)B-(U_k-L_k)+1
\ \le\ (p+1)B-K(p-B-1)+1
\ =\ (B+1)(2B+3)-(B+2)p .
\]
This is negative for \(p\ge2B+3\), so the count guarantee and even a nonempty startup width cannot both hold. The primes were chosen above that threshold, and the argument applies to all selected subsets and all \(k\).

This obstruction does not require a large adjacent prime ratio. By the prime number theorem, at sufficiently large \(x\) there is a prime between \(x\) and \(3x/2\). For a sufficiently late greedy start the next selected prime after \(r\) is therefore below \(3(r+K)/2<2r\). All the exterior adjacent ratios may be less than two. The reciprocal mass, too, can be adequate: for example on the core \(H=585\) with \(s=507\) and maximum proper-sum gap \(\Delta=2\), the abundance bound \((s-1)\tau>(s-1)(1-1/p_{\min})D/(2H)\) comfortably exceeds \(2\Delta=4\) at such a late start.

The result excludes only that **sufficient fixed-core cardinality startup**, not actual modular coverage, intervals obtained by different coefficients, a prime subset at a different core, or semiperfection of these products. This is a barrier to a universal proof through the numerical count guarantee alone. The director derived the example and bounds. Team Nonexistence independently checked the sparse reciprocal and width obstruction, and the first-abundance specialist independently checked strict primitivity and the full width claim.
