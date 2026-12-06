# Signed shifts against the sole-3 starter catalogue

**Theorem.** For an odd weird number \(N\) whose only odd divisor-sum prime is 3, let \(K\) be the deficient prefix preceding a failed ordered fold, starting from the complete part \(H\) on input primes at most 5000. Then
\[
 2K-\sigma(K)\ge
 \begin{cases}
 66,&5\mid N,\\
 8898,&5\nmid N.
 \end{cases}
\]
There is no input-height or rank cap. The certificate describes an infinite arithmetic restriction on signed shifts in addition to those two smallest allowed values. The first compatible shifts are necessary possibilities, not actual deficient prefixes.

Together with the established two-/three-row repair, this implies
\[
\begin{array}{c|cc}
 & \omega(N) & N\\ \hline
5\mid N & \ge44 & >10^{1076}\\
5\nmid N & \ge3837 & >10^{1130600}.
\end{array}
\]
The bounds concern the sole-3 family, not the original problem in full.

## Exhaustive modular projection with no height search

The [starter theorem](../hundredninetyninth/sole3-palette-and-first-gap.md) gives 1990 candidate masks for \(H\) (1718 with 5, 272 without). Every such mask contains 3 and at least two input primes with \(3\mid p+1\). Every \(J\mid N\) whose full part on primes up to 5000 is \(H\) is squarefree and has divisor sum supported on \(\{2,3\}\). Write \(J=3U\) and \(d=(\sigma(J)-2J)/6\). Then
\[
 U+d=\sigma(J)/6=2^\alpha3^\beta,\qquad
 \alpha,\beta\ge0,\qquad d\equiv1\text{ or }5\pmod6.
\]
For the last restriction, \(U\) is odd and free of 3, while \(\sigma(J)/6\) is even and divisible by 3. For any odd prime \(p\ne3\), \(p\mid J\) is equivalent to \(2^\alpha3^\beta\equiv d\pmod p\).

Put \(L=720\). For a palette prime \(p\ne3\) known to divide the mask, and \(h=(p-1)/\gcd(p-1,L)\), the residue pair \((i,j)=(\alpha,\beta)\bmod L\) must satisfy
\[
 (2^{hi}3^{hj})\bmod p=d^h\bmod p.
\]
This follows because \(Lh\) is a multiple of \(p-1\). For a palette prime \(p\) missing from the mask we disallow equality only when \(p-1\mid L\), making \(h=1\) and the projection exact. The same exact inequality applies to any nonpalette prime with \(p-1\mid L\), since no such prime divides \(J\). The eight nonpalette primes used are \(13,19,37,41,61,73,181,241\), checked by trial division and by stripping 2 and 3 from \(p+1\).

The [standard-library bitset replay](signed-catalogue.py) evaluates these necessary conditions on all \(720^2\) exponent cells, by taking intersections with exact row bitsets. It needs only the known 1990 starter masks, not a bound on \(J\). Through \(|d|\le71\) it rules out 30 signed values in both mask groups, among them \(d=-7\). The [branch-floor replay](deficit-floors.py) finds the first compatible negative shift \(d=-11\) with 5 (15 masks), and \(d=-1483\) without 5 (only mask 69373). It checks every intervening eligible negative shift \(d\equiv1,5\pmod6\). Because each test depends only on \(d\bmod p\) at the finitely many tested primes, each rejected shift also rejects its entire congruence class modulo their product. No rejected class arises from numerical upper abundance estimates. There is no assertion that a retained class, or the first retained mask, contains any integer satisfying the original divisor-sum equation.

## Consequences for ordered folds and size

Start with the same \(H\), low fringe \(g\le26\), width \(W=s-2g+1>\gamma K\) with \(\gamma=499/500\), and maximum gap \(\Delta=2\) with 5 or \(\Delta\le3\) without. Every failed fold happens at \(p>5000\), after at least seven preceding exterior primes. All restored prefixes still contain precisely \(H\) on the old palette, so the new negative-shift restriction applies at each failure. In a weird number a complete recovered profile has to be deficient, as proved in the [earlier bundle argument](../twohundredthird/multirow-repair.md). The signed-deficiency result therefore stays true through repeated repairs.

Let \(m\) be the number of remaining primes at a failure. Write \(C=33\) with 5, \(C=4449\) without, and \(x=K/p,\ y=K/u,\ z=K/v\) for the first two or three remaining primes. Abundance gives reciprocal mass greater than \(C/K\). Thus \(x>C/m\), \(x<\Delta/\gamma\), and \(x+(m-1)y>C\). In particular \(m>C\gamma/\Delta\), so when a repair is needed there are enough primes for the chosen bundle.

- **Five present.** For \(m\le31\), \(x>33/31>1/\gamma\) and \(y>(33-2/\gamma)/30>1/\gamma\). Hence \(p,u<W\) and \(2p-u<W\). The initial two rows join as before and their product row joins because \(x+y>2/\gamma\) and \(s>\gamma K\).
- **Five absent, \(p\le W/2\).** For \(m\le3819\), \(y>(4449-3/\gamma)/3818>1/\gamma\). The first rows join since \(3p-u<2p\le W\). For the product, retain the coupled bound \(x+y>x+(4449-x)/(m-1)\); this increases with \(x>2\) and exceeds \(2+(4449-2)/3818>3/\gamma\).
- **Five absent, \(p>W/2\).** Here \(X=2/\gamma>x\), and \(z>(4449-2X)/3817>1/\gamma\). Thus \(u,v<W\), and the first three rows join by spending the two optional coins \(u,v\) as before. The degree-two row follows from the earlier minimization of \(y+z+yz/x\): its lower bound \(2c+c^2/X\) with \(c=(4449-X)/3818\) is larger than \(3/\gamma\). The degree-three row follows from \(x+y+z\ge3z>3/\gamma\). All constants are rational.

Restoring the full proper-center with the remaining \(Kw\) coins and iterating is exactly the previous bundle step. Hence at the first failed fold \(m\ge32\) with 5 and \(m\ge3820\) without. Adding the earlier minimum five/ten small primes and the seven preceding exterior primes proves the table's rank bounds.

For 5 present, use \(K\ge55335V_7\) with \(V_7=6143\cdot6911\cdot8191\cdot8747\cdot13121\cdot15551\cdot23327\). Without 5, the old [first-gap logarithmic bound](../twohundredth/sole-three-nine-large-primes.md) gives
\[
 \log_2(K+1)>8898\cdot499/4500-2>984+2/3 .
\]
So \(K\ge(3/2)2^{984}\), since \(2^{2/3}>3/2\) and this lower floor is an integer. Every suffix prime exceeds \(\gamma K/\Delta\). The exact integer comparisons \(K(\gamma K/\Delta)^m>10^D\) at the two floors verify the size bounds above.

Fast next checks: refine residue projection only on the surviving first masks by lifting their exponent classes at extra nonpalette primes. More broadly, use the infinite forbidden signed residue classes with the absolute low-excess criterion rather than lengthening a finite-height search.

Credit: earlier catalogue and starter replays by the director and Team Existence, earlier signed-six closure by the director with independent scout and Nonexistence verification, new signed-mask projection and integration by the director. Team Nonexistence independently reproduced the −1483 endpoint via [literal residue cells in C++](independent-deficit-audit.cpp), with a separate [Python direct-cell check](independent-signed-residue-audit.py) for the first shifts. The [First Abundance audit](../first-abundance/signed-deficit-bundle-audit.md) independently recomputed the renewed bundle thresholds, conditional on the modular floors. External referee review is separate.
