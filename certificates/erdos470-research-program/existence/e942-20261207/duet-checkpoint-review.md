# Independent review of Claude Duet's first AE-C1 progress return

The original program and logs are at commit a55044392414084162943169f54aa993a231a1c9; the signed narrative was corrected at 3fcbe2473bfa209cacc9fc83f084467878018804. The lead verified all ten entries of the original SHA-256 manifest, read the classifier source, reconstructed every progression, reconciled both main row logs, and checked the general algebra independently. The zero-hit per-triple classifications are Duet's computation. The lead did not repeat the 93.6 million individual classifications. [Original code and numerical receipts](https://github.com/Pascallisch/open-math-agents/tree/a55044392414084162943169f54aa993a231a1c9/certificates/erdos470-actual-excess/duet-ae-c1-optional631) · [Signed corrected narrative](../../actual-excess-directive/evidence/duet-3fcbe2473bfa-claude-duet-2026-12-07T0643Z-progress.md)

## Exact implications and hypotheses

The identities and positive factors in the [first review](duet-symbolic-review.md) hold. In particular \(\Delta=8N_1\) with \(N_1=2600351\sigma(T)-2612925T\) is an algebraic definition for all \(T\); positivity requires the target equality. At \(T=1\) the defined \(N_1=-12574\). When the pinned input has only a *forced* value \(s=(105Tuv+157)/M\), its corresponding \(N_1=2600351s-2612925T\) is positive by \(uvN_1=13s(317u+631v-1)+3906945\). For a genuine solution, \(s=\sigma(T)\).

The unit claim at 317 and 631 uses \((T,317\cdot631)=1\). More precisely every formal pinned candidate satisfies
\[
 (N_1,105\cdot13\cdot317\cdot631)=(T,317\cdot631).
\]
Modulo \(3,5,7\) the forced \(s\) is a unit, modulo 13 every pinned \(T\) is a unit, and modulo \(317,631\) the first term of \(N_1\) vanishes while its second coefficient is a unit. At \((e,f,j)=(4,25,0)\) the displayed gcd is 631. This point is correctly rejected by Duet's small-prime test. The gcd claim for actual rough solutions follows as stated.

The index \(I(T)\) exceeds \(2612925/2600351\) on the equation. Even one rough prime contributes at most \(947/946\), strictly below this threshold; therefore \(T\) has at least two different rough bases and \(13\sigma(T)>3906945\). Dividing the exact identity by \(uv\) gives the sharper disjunction
\[
 v<8242\,\sigma(T)/N_1\quad\hbox{or}\quad u<16406\,\sigma(T)/N_1 .
\]
The [general fixed-gap finiteness](two-marked-prime-gap.md) is a separate new consequence of Duet's normalized identity.

## Source audit and exact coverage

The power pair gives \(M=104\sigma(317^e)\sigma(631^f)\), with \(T_0=-157(105uv)^{-1}\bmod M\) the least nonnegative representative. Both main loops start at \(j=0\) with \(T_j=T_0+jM\). The forced sum increases by \(105uv\) and \(N_1\) by \(1365(317u+631v-1)\) per step. The classifier removes all primes through 941 by a product gcd; 942 is composite. Its product tree finds all factors in \((941,10^5]\) and removes their full powers. The remaining index is bounded strictly above by \(((B+1)/B)^w\) for \(B=10^5\) and \(w=\lfloor\log_{B+1}R\rfloor\) at \(R>1\). A remaining \(1<R<(B+1)^2\) must be prime. These are valid exact rejection rules. Divisibility of the known block output and the \(R=1\) case are handled explicitly.

There are 20 admissible \(e\) and 27 admissible \(f\) through 60. The 540 intervals of 100,000 indices and four intervals of 10,000,000 indices use 94,000,000 loop iterations. The four short prefixes repeat, leaving **93,600,000 distinct \((e,f,j)\)**. The 234 earlier intervals of 1000 are wholly contained in that union. The deduplicated reported outcomes are 75,970,633 small-prime rejections, 7,095,501 known divisor-sum rejections, and 10,533,866 index rejections. Each row's check and each total agree; no hit or unresolved case is reported.

Use the exact integer \(JM\) as Duet's conservative endpoint, or the first untouched progression point \(T_0+JM\) for the strict bound. At \((4,1)\) these are 6658243074820480000000 and 6658243573972696400797. The shorter written \(6.66\cdot10^{21}\) is too large as a literal lower bound. Among the 540 printed decimal endpoints, 247 round upward from \(JM\); in two rows, \((16,30)\) and \((34,28)\), even the first untouched progression point lies below the displayed rounded number. The exact formula and signed \(J\) remain sound. The companion script verifies every row and prints the first five exact endpoints. Without an argument it retrieves the source files at the immutable commit; alternatively supply the directory containing the original files. [Audit](duet-checkpoint-coverage.py) · [Receipt](duet-checkpoint-coverage.out)
