# Physical divisor rows force the entire 3- and 5-part of the deficiency into a prime gap

Use the [three-singleton theorem](three-prime-window.md). In a sequence of putative odd weird numbers N=Kpuz let K be odd deficient, D=2K−σ(K)>0 divide K, S=σ(K)/D→∞, and let the full divisors of K represent every Dj, 0≤j≤S. The distinct fresh exterior primes p<u<z occur just once and w=z−p=o(S). Suppose 45 divides D, and the three primes occupy both nonzero classes modulo 3. Write x₁,x₂ for the two in the same class and y for the third. Set M=3^v₃(D)5^v₅(D).

Then, eventually, the normalized actual excess e=(σ(N)−2N)/D satisfies S<e≤(8/5+o(1))S. In addition x₁≡x₂ modulo M and either both xᵢ≡2y or both 2xᵢ≡y modulo M. In particular

    2M ≤ |x₁−x₂| ≤ w.

The exponents in M can grow without bound along the sequence. When 225 divides D the upper constant is 113/75. This theorem applies to every mixed-residue width in the indicated sublinear-span regime. It requires neither the midpoint condition below nor a prescribed ordering of x₁,x₂,y. The core hypothesis and smaller actual excesses remain significant restrictions. If D itself is 3,5-smooth, the inequality bounds the whole deficiency.

## The finite starting calculation

A missed sequence has p,u,z∼3S and e=o(S²) by the cited theorem. For a fixed divisor d of D, let A_d be the sums of subsets of the distinct proper divisors of d. For every i∈A_d, one exterior row with prime x can supply the amount (D/d)ix, since (D/d)t divides K for every t dividing d. Different exterior rows and the unit core row use disjoint physical divisors. Park two opposite-residue exterior rows x,y. If i,j∈A_d and ix+jy≡0 modulo d, their normalized contribution V=(ix+jy)/d is an integer. The remaining exterior row h can supply nh, 0≤n≤S, and the unit row can add any integer between 0 and S. Thus all normalized integers from V+nh through V+nh+S are represented.

For d=45,225 write r=x/y modulo d. The ratio is 2 modulo 3. For each allowed r the certificate enumerates the available sums of degrees i+j with ri+j≡0. Index their nonnegative translates by multiples of d. An ideal degree l represents an actual left endpoint lh/d+O(w), because the original degrees are bounded independently of the translate. The following are *all* successive gaps of length ≥d/3, over the first three periods, with 0 as initial endpoint. At all later periods the same residues repeat, since every untranslated degree is less than 2d. Each strict shorter gap is bridged by the S available unit digits for sufficiently large S. The required n is less than S because e=o(S²) and h∼3S. This proves the claims even near the starting endpoint where negative translates would be invalid.

| d | Exceptional r | Only uncovered ideal gap of length ≥d/3 | Largest other gap |
|---|---|---|---|
| 45 | 2, 23 | 0 to 24 | 14 |
| 225 | 2, 113 | 0 to 113 | 47 |

The two opposite pairs must therefore both be exceptional. If their orientations differ, use all three parked rows, writing their normalized residues as (2,2⁻¹,1) modulo d. At d=45 the coefficient triple (9,1,4) gives integral degree 14. At d=225 the triple (54,1,4) gives degree 59. Their intervals after adding the unit row strictly overlap both the initial unit interval and the earlier first surviving translate. Hence a miss forces the same orientation for both pairs. In a homogeneous orientation the starting gap bounds e as asserted. [Exact finite certificate and additional moduli](fractional-slices.py) · [Output](fractional-slices.out)

## Lifting through every power of 5

For m=9·5^k, k≥2, suppose 5m|D and one pair is in the double orientation modulo m. Swap its names if necessary so x/y≡2 modulo m. A breakdown at the next power would give x/y≡2+bm modulo 5m, with 5 not dividing b. Choose i∈{1,3,4,12} so bi≡−1 modulo 5. Take j=m−2i. Then (2+bm)i+j≡0 modulo 5m. The numerator i is available in its own row. In the other row use

    j = 5^(k+1) + (4·5^k−2i).

The first summand is a proper divisor of 5m absent from the divisors of m. The second is a sum of distinct divisors of m. Indeed let U_k denote all divisor subset sums of 9·5^k. Its base U₁ contains [12,21]. The identity U_k=5U_(k−1)+{0,1,3,4,9,10,12,13} sends a full [L,R] to a set containing [5L+10,5R+4]: use the representatives 0,1,12,3,4 of the five residues. At level k this guarantees the interval with endpoints (29·5^(k−1)−5)/2 and 22·5^(k−1)−1. For k≥2 it contains [4·5^k−24,4·5^k−2].

The resulting normalized outer contribution V=(ix+jy)/(5m) has coefficient sum (m−i)/(5m) between 71/375 and 1/5. Uniformly in k, V/S lies between 71/125−o(1) and 3/5+o(1), because all three prime bases are (3+o(1))S and the coefficient mass is bounded. Thus V<S and V+S>(113/75+o(1))S with fixed positive slack. It covers the entire surviving excess window from the d=225 test. This rules out every broken lift; inverse-double orientations follow by interchanging the two rows. For v₅(D)=1 or 2 the initial finite test already suffices.

## Lifting through every power of 3

Take m=5·3^h, h≥2, with 3m|D. If x/y≡2+bm modulo 3m, with 3 not dividing b, choose i=m/3±1 so bi≡−1 modulo 3. Put j=m−2i=m/3∓2. Again ix+jy≡0. Both coefficients are available from the divisors of m. At m=45 use [12,21]. If their subset sums contain [L,R], the set at 3m contains [3L+3,3R+2] by adjoining the low digits {0,1,5,6} to three times the original subset sums. In particular it contains [m_new/3−2,m_new/3+2] at every level: at the base the lower and upper margins about 15 are at least 3 and 6, and the recurrence preserves these margins.

This time the coefficient sum is (2m/3±1)/(3m). The shift V/S lies between 29/45−o(1) and 31/45+o(1), uniformly in h. Thus V<S and V+S exceeds (8/5+o(1))S. The d=45 upper bound leaves no such case. The double orientation is preserved at every level. Combining the moduli 9·5^v₅(D) and 5·3^v₃(D) gives M, with compatible orientation inherited from modulo 45. The two like-residue primes are distinct and odd, so their difference is a nonzero multiple of 2M.

## An explicit finite version

The divisibility by 2M has a finite sufficient setup. Keep the core, full digit and mixed-residue assumptions, take S≥6, and suppose that every exterior base h satisfies |h−3S|≤S/200. Suppose also 0<e≤(S−3)p, with p the smallest exterior. If N is weird then 2M divides the difference of its two like-residue exterior bases. In particular a candidate with 2M>w under these finite hypotheses is semiperfect.

Indeed w≤S/100. Each chosen physical left endpoint for degree l differs from lh/d by at most 2w, since its untranslated coefficient sum is less than 2d. For d=45,225 the distance between successive physical endpoints of strictly good degrees is at most (601/200)(14/45)S+4S/100<S, using 47/225<14/45. Therefore even if some endpoints change order their integer intervals still join. The periodic list can be stopped at (S−1)d, whose endpoint one may take to be (S−1)h: all its required nonnegative integer shifts have n≤S and the endpoint is above the target. Only the starting gap can survive. Its first positive endpoint is at most (601/200)(24/45)S or (601/200)(113/225)S, respectively. In a mixed orientation the physical bridge degree 14 or 59 gives an interval reaching past that endpoint and starting below S. Finally at a broken 3-adic level the interval reaches at least [1+(599/200)(29/135)]S, beyond the 45 starting gap. At a broken 5-adic level it reaches at least [1+(599/200)(71/375)]S, beyond the 225 starting gap. Both start below S at the same tolerance. These are exact rational comparisons independent of k and h. They extend the obstruction to some positive relative spans and impose no limiting argument on any specific input.

## First surviving width and physical controls

At the first allowed nonzero width λ=3 with one negative residue, set u=3S+2v, a=u−p, b=z−u−a=4−6v. Under the additional near-midpoint assumption |b|=o(S^(1/3)), the linear upper bound forces the exact quotient j=1 in [Nonexistence I's independent first-width calculation](../../../nonexistence/nonexistence-i-20261207/first-width-actual-excess.md). Substitution in the modulo-45 restriction leaves exactly nine (v,a) classes, reproduced in the certificate. In particular the earlier v=−7 near-example is impossible here. A possible negative v≤−55 at this stage still gives a lower bound compatible with a linear upper bound as S tends to infinity. Subsequent physical closures must be distinguished from this residue test.

A separate lifting observation works for any eligible core, at any height. Write A=K/D=(S+1)/2 and let d be the product of primes with odd valuation in A. Here D is odd, so σ(K)=DS is odd and K is a square. Thus d|D. For each divisor t of A d, the physical coin (D/d)t divides K. One can therefore test exterior selections using A and the primes alone, even in the absence of a factorization of K. This gives literal exclusions for two of Nonexistence I's prime triples at v=−7.

* At a=42 one has S=2925, A=1463=7·11·19, D a multiple of 19, e=6334, and (p,u,z)=(8719,8761,8849). Use the two proper divisors pD/19 and 11zD/19. Their sum is 5582D. The remaining 752D is represented in the unit row.
* At a=482 one has S=170125, A=85063=11²·19·37, so 19|D again, e=173534, and (p,u,z)=(509879,510361,510889). Use uD/19 and zD/19, giving 53750D. The remaining 119784D is represented in the unit row.

Every compatible complete core at either prime triple yields semiperfection. No core at the prescribed S is asserted to exist. The same test did not find certificates for the a=572 and a=662 controls. That failure is not evidence of weirdness.

The director derived the fractional-row tests, both uniform lifts and the two explicit physical certificates. Nonexistence II independently checked the finite start, gave an independent 5-adic proof and identified the homogeneous orientations. Nonexistence I independently computed the first-width reduction and its mod-45 implications. The three-prime reduction also credits Thing 2 and the literature scout. External referee review is pending.
