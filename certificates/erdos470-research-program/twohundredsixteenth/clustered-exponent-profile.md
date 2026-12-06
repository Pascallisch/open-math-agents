# Uniform exponent profile in a bounded-ratio terminal

Let \(R,D\) be fixed positive integers, let \(\kappa\ge1\), and let a deficient \(C\) with \(d(C)=D\) have \(R\) fresh odd prime bases \(C<p_i\le\kappa C\) in an extension of signed deficiency \(\delta\), with \(|\delta|\le D\). For sufficiently large effective \(C\), the sorted exterior exponents satisfy

\[
a_j\le\sum_{i<j}a_i+R-j+1\le 2^{j-1}(R-1)+1\qquad(1\le j\le R).
\]

This is a consequence of the [fixed-support interval](../twohundredfifteenth/fixed-support-inverse.md), using only the magnitudes of the bases, not the bases or factorization of \(C\). Unlike the prior top-deficiency derivation of this recurrence, it assumes the bounded ratio explicitly, rather than requiring a top core deficiency that forces it.

For \(r=R-j+1\ge2\), place the \(j-1\) smallest exponents, with total \(s\), into \(H\). The saturated gap \(B-2\) is positive by R215 and has denominator at most \(H\prod_{\text{free}}(p_i-1)\le\kappa^{s+r}C^{1+s+r}\). On the other hand R215 gives \(B-2\le(6r+1)C^{-(a_j+1)}\), since \(H\ge2D\) and the maximum free correction is below \(C^{-(a_j+1)}\). Thus \(C^{a_j-s-r}<(6r+1)\kappa^{s+r}\). At \(r=1\), the exact linear terminal identity gives \(p^{a_R}\le\sigma(H)+D(p-1)\le(6+D\kappa)\kappa^sC^{s+1}\), since the nonzero integer coefficient has magnitude at least one. This forces \(a_R\le s+1\) provided \(C>(6+D\kappa)\kappa^s\). Inductively \(s+r\le 2^{j-1}(R-1)+1\); the threshold \(C>\max\{2D,(6R+D\kappa+2)\kappa^{2^{R-1}(R-1)+1}\}\) suffices. No largeness conclusion is made outside the bounded-ratio family.

In particular this eliminates arbitrary-height exponents as an extra issue on any critical-width gap ray from [R213](../twohundredthirteenth/critical-gap-inversion.md). Indeed at \(r=R\ge2\), \(B>2\) and the saturation product telescopes to at most \(1+R/(p_1-1)\), because the primes are distinct. Thus \(p_1-1<R(2C/D-1)\), and \(p_R-p_1\le L\sqrt C\) supplies a bounded ratio. Fixing a ray and the finite classes and variance choices therefore requires only a finite set of exact polynomial substitutions at all sufficiently large heights. It does **not** prove that the resulting polynomials are nonzero or bound the unbounded set of ray shapes. As an optional exact nonidentity test for \(\delta\ne0\), an identically satisfied ray must obey at every root of \(C(m)-D/2\)

\[
D\prod_i p_i(m)^{e_i}=\delta.
\]

Taking the product over both roots with multiplicity gives the rational necessary condition \(\prod_i\operatorname{N}(p_i)^{e_i}=(\delta/D)^2\), where \(\operatorname{N}(p_i)\) is the product of the two evaluations. Any zero factor or failed prime-valuation equation proves nonidentity for that exponent vector; a pass is not conclusive. Team Nonexistence independently audited the underlying R215 interval; this derived profile and norm consequence are director work.
