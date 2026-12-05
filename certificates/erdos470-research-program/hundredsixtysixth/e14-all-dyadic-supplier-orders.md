# Excess 14 excludes a doubly-even successor on the odd supplier in the two-fresh shape

5 December. Director extension of the audited two-odd all-height boxes, with independent residue and support checks by Team Nonexistence and a separate integer-only endpoint verifier. This removes both supplier order and mod-eight restrictions from the previous all-height scope. It is not an exclusion of all excess-14 numbers.

Let N=3H with
\[
H=Aq^a r^t,\qquad A=5^b7^c89^d97^e,
\]
where b,c,d,e are positive even, a,t are positive odd, q,r are distinct fresh odd primes, and neither 11 nor 13 occurs. If 2σ(H)=3H+7 and q is the supplier of the factor 7 in σ(H), then **a≡1 mod 4**. In particular no actual E=14 completion of this shape can have 4 dividing the supplier successor a+1. There is no bound on b,c,d,e,a,t in the theorem.

## Exact reductions preceding the cover

We have v₇(σ(H))=1 because c≥2, 3∤σ(H) and gcd(H,σ(H))=7. Both q and r are 1 mod 3 because their exponents are odd. Their successor lengths are not multiples of 3, and a 7-supplier q has order either 1 or 2 mod 7: the alternatives 3 and 6 cannot divide a+1. Thus q≡1 or 6 mod 7.

Assume 4|(a+1). The factors q+1,q²+1 divide σ(q^a). Because 5 is a prescribed input and cannot divide σ(H), this forces q≡1 mod 5. The nonsquare H is 3 mod 8: the equation modulo 4 first gives H≡3 mod4 and at least one odd-exponent block at a prime 3 mod4, so 4 divides σ(H). Since A is an odd square and both a,t are odd, H≡qr mod 8 and r≡3q mod 8. Also r+1 avoids 5,7,89,97, since r is odd-exponent, the only 7 supplier is q, and the other primes are inputs.

These rules give eight progressions for q modulo 840. In each use its exact smallest possible prime q₀. The maximum saturated I(A) is 302155/202752; put M=(302155/202752)q₀/(q₀−1). Here M<3/2 in all eight. Abundance then requires r<1+M/(3/2−M), even allowing repeated r. Also I(Ar^t)<3/2 for a true normalization 2σ(H)−3H=7, since otherwise adjoining q^a would give an excess at least 2σ(Ar^t)>7. This finite lower-index test can use A at exponents (2,4,2,4) and r singleton. The core exponents on 7 and 97 cannot be 2 mod3 because 3 cannot divide their divisor sums, which justifies the floor 4.

For each remaining r and each height case t=1 or odd t≥3, the exact prefix enclosure accepts a uniform upper U<3/2 on its deficient boxes. Other boxes already overshoot. A true completion needs q<3/(3−2U) by saturation of q. The terminal rational boxes either remain below 3/2 under saturation or, at their componentwise smallest corner, have true normalized excess already larger than 7. In the latter case both H and the positive multiplier 2I(H)−3 are nondecreasing, so the true excess can only increase. A split fixes the lowest current exponent on one branch and raises its floor by the correct stride on the other. The order-one case uses a safe relaxation: it would additionally require 7|(a+1), which is not needed by these exclusions.

## Complete exact evidence

| q mod 7 | q mod 8 | q₀ | r-list size | pair-height cases | prefix boxes | terminal boxes |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 2521 | 1 | 2 | 2 | 16 |
| 1 | 3 | 211 | 5 | 12 | 14 | 32 |
| 1 | 5 | 421 | 3 | 3 | 22 | 13 |
| 1 | 7 | 631 | 1 | 10 | 2 | 50 |
| 6 | 1 | 601 | 1 | 4 | 2 | 18 |
| 6 | 3 | 811 | 1 | 2 | 6 | 2 |
| 6 | 5 | 181 | 13 | 30 | 42 | 122 |
| 6 | 7 | 1231 | 1 | 9 | 2 | 65 |

The [producer](e14-dyadic-supplier-all-classes.py) writes the [complete certificate](e14-dyadic-supplier-all-classes.json). The [independent checker](verify-e14-dyadic-certificate.py) uses integer cross-multiplication, an independent prime sieve, verifies every split partitions its whole free exponent axis, regenerates both finite candidate lists, and checks every terminal. It does not execute the producer or trust its choice of split. The 72 pair-height cases include singleton and repeated r separately. The preliminary CRT example passes the selected local tests but is deficient; it is consistent with this theorem.

The complementary cases in this family are an odd supplier with a≡1 mod 4 and a different, even-exponent supplier outside this two-fresh-odd profile. At unrestricted support the cycle partner law remains conditional; this work does not bound the number of other fresh primes.
