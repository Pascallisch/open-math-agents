# A cubic nonresidue must divide the actual normalized saturation gap

In every genuine optional-631 E942 triple the integer \(N_1=2600351\sigma(T)-2612925T\) satisfies
\[
 N_1\bmod39\in\{10,16,17,20,28,32,35,37\},\qquad N_1\ge17,\qquad \Delta\ge136.
\]
It has a prime factor that is a cubic nonresidue modulo 13 and has exponent not divisible by three. In particular no gap supported solely on primes congruent to \(1,5,8,12\bmod13\) is possible, and the gap is never a perfect cube. There is no restriction on the size of the gap, its other primes, the marked exponents, or the unmarked cofactor. The displayed lower bound is a necessary condition; attainment at 17 has not been established.

## Coupling the two residues

Keep \(u=317^e,\ v=631^f\), and use Duet's [exact gap identity](duet-checkpoint-review.md)
\[
 uvN_1=13\sigma(T)(317u+631v-1)+3906945 .
\]
Modulo 13, the nonzero cubes are \(C=\{1,5,8,12\}\), \(317\equiv5\in C,\ 631\equiv7\), and \(3906945\equiv3\equiv7^8\). Hence in the quotient group of order three, \([N_1]=[7]^{2-f}\). The original equation makes \(\sigma(Q)\) prime to 3 and \(631\equiv1\bmod3\), so \(f\not\equiv2\bmod3\). As \([7]\) has order three, both possible gap classes are nontrivial.

The original equation also gives \(\sigma(Q)\equiv2\bmod3\). Because \(e\) is even and \(317\equiv-1\bmod3\), \(\sigma(317^e)\equiv1\). Thus \(N_1\equiv2\sigma(T)\equiv1/(f+1)\bmod3\). At \(f\equiv0\bmod3\), \(N_1\equiv1\bmod3\) and its residues mod 13 lie in \(\{2,3,10,11\}\). At \(f\equiv1\bmod3\), \(N_1\equiv2\bmod3\) and its mod-13 residues lie in \(\{4,6,7,9\}\). The Chinese remainder theorem gives the eight displayed classes. The known oddness and coprimality of \(N_1\) with 105 give the stated minimum. For the prime-factor assertion, a prime to any exponent divisible by three and every cubic-residue prime to any exponent contribute the trivial cubic character.

## Transfer to an arbitrary marked support and shift

For fixed positive \(a,b,c\) and marked primes \(p_i\), in \(a\sigma(N)=bN+c\) use \(U,P,L,d\) from the [marked support identity](marked-support-smooth-gap.md). Set \(g=(a,L)\) and \(d'=d/g\). At any prime \(\ell\mid a/g\) with \(\ell\nmid c(L/g)P\), reduction of the identity gives
\[
 d'\prod_i p_i^{e_i}\equiv c(L/g)\pmod\ell.
\]
Take a prime \(s\mid(\ell-1)\) with \(s\mid b,\ s\nmid ac\). In \(\mathbb F_\ell^\times/(\mathbb F_\ell^\times)^s\) suppose one marked base \(p_j\equiv1\bmod s\) has a nontrivial class; all other marked powers have trivial class; and \([cL/g]=[p_j]^{-1}\). Since \(s\nmid\sigma(N)\), one has \(s\nmid e_j+1\). Therefore \([d']=[p_j]^{-(e_j+1)}\ne1\). This gives a height-free prime-factor obstruction for every allowable \(T\), including gaps of unrestricted size on a prescribed set of \(s\)-th power residue primes. For E942 use \(g=8,\ell=13,s=3,p_j=631\).

The lead derived the character coupling from Duet's exact normalized gap. This is an effective congruence conclusion, independent of the ineffective S-unit finiteness theorem. [Exact residue check](gap-cubic-class.py) · [Receipt](gap-cubic-class.out)

## Absolute witness floor from the completed AE-C1 ranges

For each of the 540 admissible pairs through 60, insert the first unchecked \(T=T_0+JM\) from the [audited Duet coverage](duet-checkpoint-review.md). At a fixed pair both \(Q=Tuv\) and the forced \(N_1\) strictly increase with \(j\). Each minimum over the 540 pairs occurs at \((4,1)\). Outside the rectangle \(e\ge64\) or \(f\ge61\); either \(\,317^{64}\) or \(631^{61}\) alone exceeds the minimum \(Q\) inside. Consequently every optional-631 witness, with no exponent limits, has
\[
 Q\ge42425413778974704899536624996624747,\qquad
 315Q\ge13364005340377032043354036873936795305 .
\]
This floor uses the producer's zero-hit runs and the independently checked bounds and arithmetic. It does not concern the 631-free family or other mechanisms for odd weird numbers.

Write \(K=43694728889093877571229\), the minimum first-unchecked \(N_1\) in the rectangle. If \(N_1<K\), at least one exponent is outside the rectangle, and in fact both \(e\ge30\) and \(f\ge25\). The positive divisor \(F=317u+631v-1\) divides \(N_1v(631v-1)+317\cdot3906945\) and \(N_1u(317u-1)+631\cdot3906945\). If \(e\ge64\), the first of these upper bounds for \(F\) is insufficient for every admissible \(f<25\) even at \(N_1=K-1\). The second similarly rules out \(e<30\) when \(f\ge61\). [Exact endpoints and resultant checks](optional-witness-floor.py) · [Receipt](optional-witness-floor.out)
