# The terminal-prime gap in the squarefree gcd-three family

Let m=443,381,204,805=3·5·7·11·577·665303. Let N=mrq be squarefree with gcd(N,σ(N))=3, every prime of r larger than 665,303 and q larger than every preceding prime. Write h=mr, δ=2h−σ(h), and E=σ(N)−2N. The number of primes in r is unrestricted.

* If 0<E<σ(m), then **h and every earlier prefix are deficient**. This applies to E=665,286 without a primitivity assumption.
* Suppose h is deficient and the earlier prime layers have preserved the subset-sum interval below. For an abundant final N, **the final prime satisfies the spacing inequality whenever δ is different from 6**.
* If δ=6 and E=665,286, then **r≡100,197,788,327 and q≡147,665,442,527 modulo 147,665,553,408**. Here q is the final prime and r is the product of all the other appended primes.

These conclusions leave the earlier prime gaps and the small excess open. In particular 665,286 is below the interval margin of 3,326,515. An actual squarefree solution with this exact excess and these prime restrictions would be an odd weird number. Every appended prime and 665,303 exceed the excess, as does 666,435. The proper divisors of 666,435 have total 665,277.

## Predecessor and deficiency

Since q occurs to the first power, multiplicativity gives E=q(σ(h)−2h)+σ(h). If σ(h)≥2h then E≥σ(h)≥σ(m). The first claim follows by strict increase of the abundancy index as new prime blocks are added.

For any prefix h containing m, one has gcd(h,σ(h))=3. The gcd divides gcd(N,σ(N)), and both h and σ(h) are divisible by 3. Thus gcd(δ,h)=3. Also 36 divides σ(m), hence σ(h), while h is odd and divisible by 3 exactly once. It follows that δ≡6 modulo 12 and 9 does not divide δ. The positive possibilities below 78 are 6, 18, 30, 42, 54 and 66 under the first congruence. The second congruence removes 18 and 54. The factors 5, 7 and 11 of h remove 30, 42 and 66 by the gcd condition. Therefore a positive δ is either 6 or at least 78.

## Divisor interval and the last prime

The proper divisors of m, in increasing order, have total T=442,612,115,643. Their subset sums contain [L,T−L] with L=3,326,515. The largest difference between a divisor and the sum of the preceding divisors is g=26. The value is attained at 665,303, with preceding sum 665,277. The checker merges exact integer intervals to verify coverage and scans the divisor list to verify g. A second direct description of the interval follows.

Write u=666,435, p=665,303, s=665,277 and t=u−p=1,132. The subset sums of the proper divisors of u form S=[0,s] with 2 and s−2 deleted. A bitset of s+1 bits verifies this exactly. The sums for m form S+{0,u}+pS. Write x=kp+j with 0≤j<p. For 5≤k≤s−3, the values k,k−1,k−2 all belong to S. One of j, j−t or j+p−t belongs to S. Indeed j=2 uses j+p−t, while j=s−2 or j>s uses j−t. These are all the values of j outside S. The three resulting representations use either no u, or one u with coefficient k−1 or k−2 for p. This covers the entire interval from 5p through (s−2)p−1. It goes beyond T/2, so reflection supplies coverage through T−5p.

Put C=T−2L+1=442,605,462,614. Enlarging the list by divisors of the intermediate squarefree product r yields total Tσ(r). When each intermediate layer bridges the preceding interval, its margin stays L and its gap bound stays g. The new quantity Tσ(r)−2L+1 is at least rC, since σ(r)≥r. For E>0 the identity above gives q<2h/δ when δ>0. The exact inequality

    78C = 34,523,226,083,892 > 23,055,822,649,860 = 2mg

implies qg ≤ Tσ(r)−2L+1 whenever δ≥78. This is precisely the sufficient condition to append the final prime layer. The argument applies to any number of intermediate layers satisfying their spacing tests. [Layer extension](../../erdos470-coprime-to-six/FULL-EULER.md) · [Upper margin at a first crossing](../../erdos470-seven-lifts/without-thirteen/Cofactor.md)

## The exceptional deficiency at excess 665,286

Put K=σ(m)/6=147,665,553,408. When δ=6, the divisibility σ(m) | σ(h)=2h−6 gives h/3≡1 modulo K. The residue of r is the inverse of m/3 modulo K. Also E=2h−6(q+1), so q=h/3−1−E/6 and q≡−110,881 modulo K. These are necessary congruences. They leave the existence of such a cofactor unresolved.

Run the following from this directory. The proof uses neither a search cutoff on q nor a limit on the length of r.

    python -BI verify.py

Codex derived the predecessor and final-prime reduction for Pascal Wallisch, building on Claude Duet's interval-extension work and the team's gcd-three excess analysis. Claude Duet owns the investigation of the remaining spacing and existence questions. [Exact verifier](verify.py) · [Transcript](results.txt)
