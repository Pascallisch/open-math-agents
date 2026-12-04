# The deficiency-five case of a three-prime divisor gap

For an odd deficient integer h write d(h)=2h−σ(h). Suppose a divisor k violates the inequality 1/k + Σ_{v|h, v≤k} 1/v ≤ 2, and every proper divisor of h satisfies the inequality at all its divisors. Suppose k contains precisely three distinct primes p<q<r and p≥864. The [three-prime reduction](../three-prime-deficient-core/rank-three.md) gives h=Ck with gcd(C,k)=1, C<p, D=d(C) equal to four or five and 0<E=d(h)<D. We treat D=5, for which that reduction also proves C>5p/6, C is a square, 9|C and 5∤C.

* At every such denominator, E is 2 or 4. If E=4, the three exterior exponents, in increasing order of magnitude, must be (1,2,2). The singleton prime π is 1 modulo 12. The other two primes are 2 modulo 3.
* If this k is the largest violating divisor of h, then E=4 and 3²·7⁴ divides C. For an arbitrary violating k with three primes, E=2 may give a different violating divisor whose number of prime factors or least prime changes.

These are necessary conditions for an auxiliary inequality. They leave the singleton and two squares, the possible change from deficiency five to two at an arbitrary denominator, the deficiency-four case, smaller primes and other ranks to investigate.

## Two odd terminal deficiencies

Put S=σ(C)=2C−5. Then S is 5 modulo 8, 1 modulo 3, and coprime to 15. If E is odd then σ(h) is odd, so the odd integer h is a square x². Every prime ℓ of S divides 2x²−E by multiplicativity. For E=1 or 3 we get (2E/ℓ)=1 because ℓ is coprime to 2E. Thus the Jacobi symbol (2E/S) must be 1. But (2/S)=−1, and quadratic reciprocity gives (3/S)=1 since S is 1 modulo 12. This excludes E=1 and E=3. For E=1 the same argument yields the familiar stronger fact that every prime dividing σ(h) for an odd almost-perfect h is ±1 modulo 8. Every unitary divisor C of such h has σ(C)≡±1 and d(C)≡1 or 3 modulo 8. See Ibrahim A. N. Shnoudi, [Lemma 11.18 of his overview](https://doi.org/10.5281/zenodo.23674490). The deficiency-one congruence is credited to prior work.

## Bounding the exterior exponents uniformly

For a product H consisting of C and some, but not all, complete exterior prime powers, all divisors below C divide C. Its inequality at the denominator H/C yields d(H)≥5: indeed H(f_{H/C}(H)−2)=d(C)−d(H), by complementing divisors. Let j factors remain, with least base u and product T. Telescoping the j saturated ratios gives I(T)=σ(T)/T ≤ (u+j−1)/(u−1), since the bases are distinct. From (2H−d(H))I(T)=2H−E/T we get (u−1)d(H)≤j(2H−d(H))+(u−1)E/T. As E<d(H) this yields u d(H)<2jH when j≥2. For j=1 use d(H)−E=(2H−u d(H))(1+u+⋯+u^{v−1}) for T=u^v. In particular p<6C/5. After saturating one prime, I(H)≤(2−5/C)(C+2)/(C+1)<2−3/C, so q<4C/3. After two, I(H)≤(2−5/C)(C+3)/(C+1)<2−1/C, so r<2C.

Let e≤f≤g be the three exponents ordered by size. Fix any complete exterior factors and replace the remaining L geometric factors in the abundancy ratio by u/(u−1). The resulting Z has denominator dividing Q=C∏fixed u^v ∏remaining(u−1), and Z≠2. The largest unfixed prime divides its numerator and cannot divide 2Q. Also Z<3 by the preceding prime bounds or by saturating all three bases at C+2. If every remaining exponent is at least two, h/Q>4. Thus Z<2 would imply 2−Z≥1/Q>E/h=2−I(h) although Z>I(h). It follows that 1/Q≤Z−2<3Σremaining u^(−v−1).

Write s for the sum of the fixed exponents. With L=3,2,1 respectively we can bound Q≤κ C^(1+s+L) with κ=(6/5)(4/3)2, (6/5)(4/3)2³, (6/5)(4/3)³2⁵. These coefficients are successive bounds obtained by fixing the least exponent at each stage. They follow by assigning the largest exponent to the largest base bound, allowing each unfixed base exponent one in Q. In each stage 3Lκ<C since C>720. A least remaining exponent greater than s+L would force Q·3Σ u^(−v−1)<1. Therefore e≤3, f≤e+2 and g≤e+f+1.

## Parity, residues and the largest violating divisor

At E=4, σ(h)=2(h−2) has exactly one factor 2. Since C is a square and S is odd, k has precisely one prime π of odd exponent a. The sum 1+π+⋯+π^a=(1+π)(1+π²+⋯+π^{a−1}) has exactly one factor 2 only if π≡a≡1 modulo 4. The exponent bounds give g≤9. Exponent 5 is excluded since 3 divides σ(π⁵) for any π>3, whereas 3∤σ(h). At exponent 9 the other exponents would be even and obey e≤2, f≤4, so g≤7. Hence a=1. The next exponent is even and at most 3. It is 2, and the final even exponent is 2 or 4.

Since 3∤σ(h), neither π nor a squared base can respectively be 2 or 1 modulo 3. The singleton thus contributes 2 modulo 3 to σ(k), and any square contributes 1. At exponent four the contribution must also be 1, since σ(h)≡2 and S≡1 modulo 3. Its base is 2 modulo 3. Another necessary filter follows from 5k≡4 modulo S, with gcd(5k,S)=1. As (5/S)=(2C/5)=−1 and k is π times a square, we get (S/π)=(π/S)=−1.

To exclude (1,2,4), call its fourth-power prime v and its squared prime u. Put H=Cπu². Multiplying d(Hv⁴)=4 by v−1 gives the integer

    L = [σ(H)−4(v−1)]/v⁴ = σ(H)−(v−1)d(H).

It is positive since v<2C and H>C⁴. Since σ(H) has exactly one factor 2 and d(H) is even, L≡2 modulo 4. Modulo 3, σ(H)≡2, d(H)≡1 and v≡2, so L≡1 and L≥10. On the other hand, writing I(C)=(2−4/h)/I(k) and expanding the three saturated factors gives 5/(2C)<1/v+1/u+1/π. Indeed the positive pair terms minus the triple term in ∏(1−1/s) are at least 1/(uπ), which absorbs the loss 4/h. Therefore C/u+C/π>3/2 since v>C. Write b=u/C∈(1,2). Then (π/C)b²<2b³/(3b−2)≤4, the latter function increasing on [1,2]. The exact formula for L now gives

    L < (2C−5)(π+1)(u²+u+1)/v⁴ < 8(1+1/C)(1+1/C+1/C²) < 9.

This rules out the fourth power for every denominator in the theorem.

If k is the largest violating divisor, every proper divisor b of C obeys b−Σ_{v|C,v<b}v ≤ E. Indeed h/b>k, and multiplying f_{h/b}(h)−2 by h gives exactly this gap minus E. The first two divisors of C are 1 and 3. Its next is proper and is at least 7 because 9|C, 5∤C and C>720. Thus E=2 is impossible. At E=4 the next divisor is at most 8, hence is 7. Its exponent in C is even; exponent two would give 3|σ(7²)|S, so it is at least four.

Team Nonexistence proved the exponent bounds, residue obstructions, exclusion of the fourth power and the distinction for the largest violating divisor. The director independently reconstructed the estimates and verified the reductions, including the character check by prime divisors of 2x²−E. The literature scout identified Shnoudi’s prior result. Dot’s external review remains pending.
