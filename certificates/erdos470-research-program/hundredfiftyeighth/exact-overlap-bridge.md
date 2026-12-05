# A two-sided exact divisibility bridge for the precursor

Let \(A=8633,\ B=8064,\ r\ge17\) be an odd prime, \(a\) odd, \(U=Z^2\), \(R=\sigma(r^a)\), and \(V=r^a U\). In this note \(r\) and \(Z\) are coprime, \(V\) is odd and coprime to the seed 906465, and we are testing a necessary exact-square precursor identity:
\[
AU=r+kR,\quad k>0,\qquad J=\frac{r-1+kr^a}{B}\in 2\mathbb Z+1,\qquad S=\sigma(U).
\]
Then \(BR J=AV-1\), so precursor equality means \(J=S\). The condition \(BS\le AU\) is necessary in an exact solution by strict monotonicity of abundancy under multiplication by \(r^a\); it can thus be imposed as a filter in the statements below.

## From a modulus and partial output supply to equality

Let \(D\) divide both \(S\) and \(J\). Let \(C\) be odd, coprime to \(D\), with \(J\equiv S\bmod C\). A nonzero discrepancy must be at least \(2CD\), since \(J,S\) are odd. On the other hand
\[
1-\frac1r<\frac JS
 <\frac AB\frac r{r+1}.
\]
For the lower inequality, use \(BS\le AU\), giving
\[
J/S\ge (r^a-1/(AU))/R
   =1-\frac1r+\frac{1/r-1/(AU)}R>1-\frac1r.
\]
For the upper inequality, use \(S\ge U\), \(R/r^a\ge1+1/r\), and the strict subtraction of 1 in \(BR J\).

Thus exact equality follows if
\[
\frac SD\le
\min\left\{2Cr,\frac{2CB(r+1)}{(A-B)r-B}\right\}.
\]
For these constants both upper errors are less than \(569/8064\), so the convenient uniformly sufficient condition is \(S/D\le\lfloor 2C\cdot8064/569\rfloor\).

- With \(C=1\), the largest uniformly permitted odd leftover is 27. The sharper two-sided formula improves some small-\(r\) cases.
- If the actual numerator residues \(B\sigma(V)\equiv-1\bmod A\) hold, then \(C=A\) is available. Indeed \(J\) and \(S\) are units modulo \(A\), \(BR\) is invertible there and \(BR(J-S)\equiv0\). The permitted odd leftover is now 244697.
- If one also verifies \(B\sigma(V)\equiv-1\bmod r^b\) for \(1\le b\le a\), one can take \(C=A r^b\). Again \(BR\) and \(S\) are units at \(r\). The leftover tolerance grows proportionally to \(r^b\).

This works at arbitrary cofactor rank. It is a sufficient condition involving **actual shared output divisibility**, not a claim that such a large portion \(D\) is forced.

A two-sided version shows why input precision can substitute for output completeness. If \(\gcd(Z,BSR)=1\) and \(BRS\equiv-1\bmod Z\), take \(C=Z\). It suffices to verify \(D\mid J,S\) with
\[
D\ge\frac{569A}{2B^2} Z.
\]
Indeed \(S\le (A/B)Z^2\) and the strict error bound then gives \(|J-S|<2ZD\). In either formulation, the goal is to match exact valuations, not just signs of actual factors.

## Forcing a fixed divisor-sum block to match

Fix \(r,a\) and write \(U=s^2q^2\) with \(q\) fresh prime, \(T=\sigma(s^2)\) and \(s\) odd. Assume a reduced residue for the exact-square/quotient-parity test modulo \(2BR\) is known, as in the [previous lifting rule](../hundredfiftyseventh/combined-precursor-controls.md). Suppose \(A r s\) is a unit modulo every prime of \(T\), with \(Ar\) a square at every such prime. Then one can force \(T\mid J\) without losing the exact square identity or its quotient parity: enforce
\[
A r^a s^2q^2\equiv1\pmod {BR T}
\]
at all additional odd powers. If an odd prime of \(T\) already divides \(BR\), the old root is a simple root there and lifts to the larger power. For a new odd prime of \(T\) choose a simple root using the stated character and lift. The two-adic parity condition is unaltered since \(T\) is odd and the odd congruences are separate CRT factors. Further constraints at primes outside these moduli may be imposed separately. A congruence already specified at a prime of \(T\) must of course be compatible. This gives a progression of actual prime \(q\) by Dirichlet, but does not automatically certify every output sign of the moving block.

## Certified examples, and the remaining failure

At \(r=9473,\ a=5,\ s=41\), so \(T=1723\), Team Existence lifted the fixed supplier and certified a prime \(q\) and prime \(\Phi_3(q)\) for which every actual factorwise sign passes. The director replays the integer certificate. [Team result and evidence](m6-1723-supplier.md)

The director separately imposed the actual output congruence at \(r\), by taking the root \(q=3889\bmod9473\) of \(BR\,1723\,(q^2+q+1)\equiv-1\bmod9473\). This root and the other root 5583 lift all the way to \(r^5\), without colliding with the 1723 root condition. At precision \(r\) we independently certified \(q=11433663794474879609268869706846077752331\) and \(\Phi_3(q)\) prime. The exact-square identity, parity and all earlier congruences and factorwise signs hold, and \(D=\gcd(J,S)=1723\). But \(S/D=\Phi_3(q)\) greatly exceeds the overlap tolerance \(2318021856\) at \(C=A r\). Neither example is an equality or witness. [Director certificate replay](check-overlap-control.py)

For this fixed-core one-moving-prime family the unresolved block has a simpler global obstruction. The exact equation modulo \(q\) would require \(q\mid BRT+1\), since \(\sigma(q^2)=1\bmod q\). This is a fixed positive integer smaller than both displayed movable primes. For two or more genuinely moving input blocks, it becomes a coupled supply problem, not the same one-variable obstruction.

Director derived partial output plus input overlap, and the shared-prime lifting rule. Team Nonexistence independently proved the basic criterion and sharpened the upper ratio by \(r/(r+1)\). Team Existence independently built the certified fixed supplier progression. [Independent ratio audit](precursor-overlap-criterion.md)
