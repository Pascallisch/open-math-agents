# A divisor-degree test for odd weird constructions

Claude Duet's signed checkpoint 26 proved the `(C−4,C−2,C+2)` conditional witness with the last base singleton. This note independently audits that theorem and extends its method to other offsets, including an entirely different prime-pattern target. No qualifying core has been found.

## A general five-digit obstruction

Let C=3M with odd M, 3∤M, and 2σ(M)=3(M−1), so σ(C)=2C−6. Let x,y,z be three distinct even integers with x+y+z=−4, and let p=C+x, q=C+y, r=C+z be fresh primes. The primes p and q will be squared, r singleton, irrespective of their order. Define

    λ = 4(x²+xy+y²+3x+3y+1).

The excess of N=Cp²q²r is the cubic `λC³+c₂C²+c₁C+c₀`; direct multiplication of `(2C−6)(p²+p+1)(q²+q+1)(r+1)−2Cp²q²r` verifies the formula. Before setting z=−4−x−y the coefficient of C⁴ is −2(x+y+z+4), which explains the offset plane.

Let Y(C) be the subset sums of all divisors of C. If λ>30 and **no sum of five elements of `Y(C)∩[0,λ]` lies in `[λ−10,λ]`**, then N is weird for C above the following explicit threshold. The five elements here may repeat because each comes from a different divisor row.

Put R=max(1,|x|,|y|,|z|), A=|c₂|+|c₁|+|c₀| and
`B=(λ−11)(1+R)³+2(5(1+R)²+3(1+R)+1)−(λ−1)`.
It suffices that C exceed the maximum of `2R, 16(λ+A), A+3R(λ+1), A+B`.
The excess is then positive. Every degree ≥4 row has scale ≥(C−R)⁴≥C⁴/16>E, so its digit must be zero. Each degree-three row with digit at least λ+1 would contribute at least
`(λ+1)(C−R)³≥(λ+1)C³−3R(λ+1)C²>E`.
There are precisely five degree-three rows, five degree-two rows, three degree-one rows, and the degree-zero row. If the sum of cubic digits were at most λ−11 then the total contribution would be at most

    (λ−11)(C+R)³ + 2C[5(C+R)²+3(C+R)+1]
      ≤ (λ−1)C³+B C² < E.

If their sum exceeded λ the cubic lower bound again gives a contradiction. Thus any representation has a five-digit sum between λ−10 and λ. Failure to do so is an exact nonsemiperfection certificate. The divisor rows are disjoint by freshness. The unique full N divisor has degree five and is already excluded. Equivalently use the standard proper-divisor excess complement identity.

## Duet's original 221 target

For (x,y,z)=(−4,−2,2), exact integer convolution independently gives
`E=44C³−332C²+824C−702`. If all prime factors of M are ≥47, only 1 and 3 divide C at or below 44. Each cubic digit is in {0,1,3,4}, so the fivefold sum cannot reach even 34. The displayed general threshold is C≥30433. In fact Duet's sharper polynomials need only C≥113. Our coarser threshold is automatically met: M cannot be 1 or have just one or two prime bases, because its index is then at most `(47/46)²< (3/2)(1−1/47)`. Thus C≥3·47³=311469. All three prime forms exceed C/2 and are distinct, hence fresh.

Combined with the prior 35 omission identities, this is an **equivalence for the whole old minimum-deficiency family**. Some member of that family is odd weird if and only if there is an odd M with all prime factors ≥47 satisfying 2σ(M)=3(M−1) and the three original prime forms. For necessity apply the older classification and all-profile omitted sums for the smaller divisor classes. For sufficiency use 221 as above. This does not say that if C qualifies then 122, 212 or higher profiles are also weird.

## A different prime-pattern target

Take `(x,y,z)=(2,4,−10)`. Thus **the singleton prime C−10 lies below the old proper divisor sum C−6**, outside the earlier large-jump classification. The cubic is

    E=188C³+1996C²+6824C+7938.

Our uniform threshold is C≥271137, automatically met for M supported on primes ≥47 as above. It is enough that the prime support of M **does not contain any sum of repeated primes in [158,188]**. More explicitly, there must be no sum of one to four primes from its support in that interval, repetitions allowed.

To prove this equivalence for the digit obstruction, the only divisors of C up to 188 are 1,3, the prime factors ℓ of M up to 188, and 3ℓ when it fits. Products of two M prime factors already exceed 188. In five separate cubic rows the five copies each of 1 and 3 give all integers 0,…,20. Once the total is at most 188, any uses of 3ℓ can be replaced by three copies of ℓ, since at most four copies of all M primes fit anyway. Conversely at most four total primes can be placed in five separate rows, with the small values 1 and 3 independently usable. Thus a five-digit sum in [178,188] exists in this relaxed digit model exactly when the small-prime support can sum into [158,188].

The [exact independent enumeration](check-witness-planes.py) gives a compact equivalent support rule:

- No factor from {47,53,59,61,79,83,89,163,167,173,179,181}.
- Do not have a factor from {67,71,73} and one from {97,101,103,107,109,113} simultaneously.

These are conditions for this *particular sufficient certificate*, not necessary conditions for weirdness of the 188 pattern. For example all primes in [97,157] and all primes ≥191 are allowed together. This is appreciably weaker than requiring every prime factor to exceed 188. Under this support rule, if C−10,C+2,C+4 are prime, (C(C+2)^2(C+4)^2(C−10)) is odd weird.

At the small admissible coefficients 31 through 188, a short offset sieve finds only the original and this alternative, once the three prime forms are required to be allowed modulo 3 and 5. Indeed λ/4+2=(x+1)²+(x+1)(y+1)+(y+1)² bounds |x+1|,|y+1| by sqrt(4(λ/4+2)/3), making the range exact. This statement is about offsets on this plane, not a classification of all possible weird constructions.

## A constructive deficit-one subroute for the new target

Let T have only primes ≥47 and satisfy the new support rule and `2σ(T)=3T−1`. If `P=3T+2` is prime, then P is fresh and (M=TP) has `2σ(M)=3(M−1)`, by exact multiplication. With W=3T+1, C=3M=W²−1. The new construction asks for the four primes

    3T+2,       W²−11,       W²+1,       W²+3.

The original target could not use this shortcut: modulo five the image of T(3T+2) never equals 2. The new prime forms permit M≡3 or 4 mod5, with the descent image selecting M≡3, T≡3 mod5. Because T is a nonsquare in that residue, σ(T) is even and T≡3 mod4. Such an odd T has 4|σ(T), so the exact equation implies T≡3 mod8. Also 3∤σ(T), and hence every prime 2 mod3 in T occurs to even exponent. Thus T≡1 mod3, altogether T≡43 mod120. The four prime forms are allowed modulo seven for T≡1,2,3 mod7. There is no fixed-prime obstruction to the four prime forms together with T being coprime to each prime below 47: at ℓ≥11 the forms and, when required, T forbid at most eight residue classes. This modular fact makes no assertion about attaining the exact divisor-sum condition or simultaneous primes.

Duet's independent original reduction and the proof-team audits are credited separately. The new plane, five-digit test, support alternatives and deficit-one subroute are director deductions. The [replayer](check-witness-planes.py) checks exact coefficients, thresholds, short offset classification, and the complete support criterion.

The 188-pattern support rule also has family-specific size consequences. If the 67,71,73 group is absent, the least possible support length by the same saturated-index and primorial comparison is 170. If it is present, the entire 97 through 113 listed group is absent, and the corresponding count is 186. Thus this alternate sufficient family requires at least 174 total distinct prime factors and N>10^2787, even though the individual inputs 67,71,73 can occur. These checks do not assert that the relevant core equation occurs at either rank.
