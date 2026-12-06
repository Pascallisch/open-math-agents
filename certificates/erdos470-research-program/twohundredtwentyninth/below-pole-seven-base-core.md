# The below-threshold singleton core needs at least seven prime bases

Suppose an odd weird number of exact excess four has form \(N=qCp^e\). The unique odd-exponent prime \(q\) is a singleton, \(C\) is an odd square, \(p\equiv1\bmod3\), \(e\equiv2\bmod6\), and \(p,q\) are distinct fresh primes for \(C\). Such a marked \(p\) is compulsory by the [cubic supplier theorem](../twohundredtwentyfourth/excess-four-cubic-supplier.md). Write \(D=2C-\sigma(C)\). In the branch \(t=Dp-2C<0\), we prove

\[
\omega(C)\ge7,\qquad \omega(N)\ge9.
\]

The conclusion is unrestricted in the heights of \(C,p,q\) and all exponents. The result is restricted to the marked below-threshold branch.

## Necessary interval and prime supports

The sign of \(t\) implies \(I(C)=\sigma(C)/C>L_p=2-2/p\). Since \(Cp^e\) is deficient by the [singleton inversion](../twohundredtwentyfifth/singleton-cubic-pole.md), multiplicativity implies

\[
L_p<I(C)<U_p=\frac{2p^2}{p^2+p+1}.
\]

The upper bound uses \(e\ge2\) and is strict. In fact \(I(C)<L_p/(1-p^{-e-1})\); the broader interval above suffices. There is no prime 3 in \(N\), and \(\gcd(N,\sigma(N))=1\) since \(\sigma(N)=2N+4\) and \(N\) is odd. Thus the prime bases of \(C\) exclude \(3,p\), and all prime divisors of \(\Phi_3(p)=p^2+p+1\), which divides \(\sigma(p^e)\).

Write \(\operatorname{sat}(S)=\prod_{r\in S}r/(r-1)\). For \(\omega(C)\le5\), the three saturated bounds from the five smallest eligible primes already contradict \(I(C)>L_p\): for \(p=7\) use \(\{5,11,13,17,19\}\) even before removing 19; for \(p=13\) use \(\{5,7,11,17,19\}\); and for all \(p\ge19\) use \(\{5,7,11,13,17\}\) and \(L_p\ge36/19\). These three products are \(46189/27648,\ 24871/13824,\ 17017/9216\), respectively.

Assume six bases. Even saturation at \(5,7,11,13,17,19\) requires \(2-2/p<323323/165888\), hence \(p<331776/8453<40\). With \(p\equiv1\bmod3\), the list is \(7,13,19,31,37\). For \(p=7\), the factor 19 of \(\Phi_3(7)\) must be excluded, leaving \(\{5,11,13,17,23,29\}\) as the maximal six-base saturation set; it falls below \(12/7\). For \(p=37\), the factor 7 of \(\Phi_3(37)\) is excluded, and again the top saturation falls below \(72/37\).

For each other \(p\), let \(S_5\) be the largest five-base saturated index allowing the exclusions above, and let \(r\) be the largest of the six actual prime bases. Then \(L_p<S_5 r/(r-1)\), so \(r<L_p/(L_p-S_5)\). The entire support calculation is:

| \(p\) | Possible six-base supports |
| --- | --- |
| 13 | \(\{5,7,11,17,19,r\}\), \(r=23,29,31,37\) |
| 19 | \(\{5,7,11,13,17,r\}\), \(r=23,29,31,37\) |
| 31 | \(\{5,7,11,13,17,19\}\) |

The [exact replay](check-seven-base.py) enumerates the prime subsets only under this proven cutoff. Such an enumeration does not bound any exponent.

## Exact exclusion of every support

All base exponents of \(C\) are positive even. When \(p=13\) or 19 in the table, the indices at 7 and 11 must come from exponents at least 4 and 6, respectively. Indeed \(\sigma(7^2)=3\cdot19\), \(\sigma(11^2)=7\cdot19\) and \(\sigma(11^4)=5\cdot3221\) each contain an input prime, either in \(C\) or equal to the marked supplier \(19\). At any support containing 31 or at supplier \(p=31\), the exponent of 5 is at least 6: \(\sigma(5^2)=31\) and \(\sigma(5^4)=11\cdot71\).

- At \(p=13\) or 19 with \(r=23\), the lower index with all six exponents only two already exceeds \(U_p\).
- At \(r=29\), imposing only the foregoing exponent floors at 7 and 11 likewise puts the lower index above \(U_p\).
- At \(r=31\), using the floor 6 at five and the floor 2 everywhere else is sufficient.
- At \(r=37\), even saturating the other five bases with exponent two at five gives an upper index below \(L_p\). Exponent four at five is forbidden by the factor 11 in its divisor sum. Exponent six at five together with the floors at seven and eleven gives index greater than \(U_p\).
- For \(p=31\), the same floor 6 at five, with the other exponents merely at least two, makes the index greater than \(U_{31}\).

The inequalities are strict and checked as fractions. These exhaust the six-base case and prove the result. Team Existence derived the saturation and input-output support restrictions and independently closed the supplier cases. The director combined them with the exact deficiency ceiling to close the entire interval problem and prepared the support and floor replay. Team Nonexistence independently regenerated the list and all strict comparisons. There is no witness and the seven-or-more-base case remains open.
