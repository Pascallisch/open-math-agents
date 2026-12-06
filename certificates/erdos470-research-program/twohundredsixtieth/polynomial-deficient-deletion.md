# A fixed-deficiency polynomial core cannot be assembled from a second bounded-deficiency core by one prime power

Let an odd polynomial core \(H(t)\) be given by one of the [three R258 witness lattices](../twohundredfiftyeighth/three-witness-lattices.md), and impose \(\sigma(H(t))=2H(t)-10\). For every fixed \(D>0\), only finitely many parameter values admit an exact prime power \(r^a\parallel H(t)\) such that the proper cofactor \(M=H(t)/r^a\) has deficiency \(d=2M-\sigma(M)\le D\). In particular every such one-power deletion has deficiency tending to infinity along unbounded qualifying parameters, uniformly over the choice of deletion. This does not require a rank limit or a height limit.

On any unbounded qualifying sequence, deletion of the full power of the largest prime leaves a proper cofactor with abundancy index tending to two **from below** and absolute deficiency tending to infinity. In the \(t\equiv2\pmod8\) row the corresponding conclusion holds for deleting the unique odd-exponent prime power, and the remaining cofactor is an odd square. The assertions concern hypothetical qualifying cores and prove no such sequence exists with bounded deletion deficiency, not that any qualifying core exists.

## Deficiency factorization

Use a fixed core deficiency \(\delta>0\) for the calculation, then specialize to 10. Since \(M\mid H\) is proper and deficient \(H\) has index below two, \(d>0\). Let \(S=\sigma(M)=2M-d\). Multiplicativity gives
\[
\delta=d r^a-S\sigma(r^{a-1}).
\]
Since \(r^a=1+(r-1)\sigma(r^{a-1})\), this is equivalent to
\[
(2M-rd)\sigma(r^{a-1})=d-\delta.
\]
If \(d=\delta\), then \(2M=rd\), forcing \(r\mid M\) as \(r\) is odd, a contradiction. For \(a\ge2\) and bounded \(d\), the nonzero right side bounds \(\sigma(r^{a-1})\), so it bounds both \(r\) and \(a\). The equation then bounds \(M\), hence \(H\) and the parameter. This part does not use the polynomial form. In particular for \(a\ge2\) and \(r\ge\delta\) the equation forces \(d\ge\delta+\sigma(r^{a-1})\). If \(d<\delta\), then \(0<\delta-d<\delta\le r<\sigma(r^{a-1})\), which is impossible.

For \(a=1\) the same identity gives \(dH=2M^2+(\delta-d)M\) and hence
\[
(4M+\delta-d)^2=8dH(t)+(\delta-d)^2.
\]
This is a curve equation, even when the original divisor sum of \(M\) is not further specified.

## Every relevant fiber has genus three

Write \(A(t)=25H(t)\). Its polynomial in the critical value variable, \(\operatorname{Res}_t(A(t)-z,A'(t))\), has, up to a positive constant, the coefficient vector
\[
(514714375,-238144430634,38827735961475,-3233263574098250,
148925546056991250,-3606862401173250000,35570028215232421875)
\]
in descending degrees. The [exact resultant replay](check-critical-values.py) verifies the vector. Every term is nonnegative for real \(z\le0\), with positive constant term. Thus \(A(t)-z\) is squarefree for every nonpositive real \(z\), including zero.

In the square equation for a fixed positive \(d\), its right side is a nonzero constant multiple of \(A(t)-z\) with \(z=-25(\delta-d)^2/(8d)\le0\). This is squarefree of degree seven and hence defines a smooth genus-three hyperelliptic curve after passing to the standard projective model. On a fixed lattice \(t=c+25n\), \(n\) and \(4M+\delta-d\) are integers. The invertible affine substitution preserves degree and squarefreeness, and fixed denominators may be cleared. Siegel's theorem on integral points gives finitely many parameter values for each fixed \(d\); the assertion for \(d\le D\) is a finite union. No numerical bound uniform in \(d\) is claimed. The same calculation works for any fixed positive \(\delta\) if that deficit is imposed on this polynomial, though the R258 witness identity uses exactly 10.

## The descending near-abundant cores

The core polynomial is irreducible of degree seven over \(\mathbb Q\) by reduction modulo 13, as in R259. On each affine lattice the integer polynomial remains irreducible. For any fixed finite prime set, its values supported on that set give a Thue–Mahler equation for the primitive homogenized form at \((n,1)\). Standard Thue–Mahler finiteness applies because the degree is at least three and the form is irreducible. Thus the largest factor \(r\) tends to infinity along unbounded qualifying parameters, not merely along some subsequence.

When this \(r^a\) is removed, \(1<\sigma(r^a)/r^a<r/(r-1)\) so the cofactor has index tending to two. Its deficiency tends to infinity by the previous result, and it is strictly deficient. This setup does not assert that the proper cofactor remains in the original polynomial family.

For \(t\equiv2\pmod8\), the R257 residues give \(H\equiv3\pmod8\) and \(v_2(\sigma(H))=2\). Each odd-exponent prime contributes its \(r+1\) factor. A 7-residue prime would already contribute at least three twos. Without such a prime, the product of odd-exponent residues can be 3 only if a 3-residue prime occurs, using both twos. Thus the odd-exponent prime is unique. Write \(H=rs^2\) with \(s\) possibly divisible by \(r\). For a fixed \(r\), this is again a genus-three square equation, since \(H(t)\) is squarefree as a polynomial. Siegel forces only finitely many parameters for each fixed \(r\), so this particular prime tends to infinity on any unbounded qualifying sequence in the row. Removing its whole prime power leaves an odd square with the two claimed properties.

This provides an unbounded-deficiency obstruction to trying to obtain the whole fixed-deficiency witness family from other bounded-deficiency cores. It leaves open whether the polynomial family has any matching core and whether a comparable descent can be proved for arbitrary odd near-perfect numbers.

Director's polynomial and deficiency argument. [Team Nonexistence independently checked](polynomial-deficient-deletion-audit.md) the exact relation, finiteness hypotheses, near-abundant deletion and the square subcase. The resultant is separately reproducible from the displayed polynomial.
