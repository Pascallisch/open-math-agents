# A product constraint for any number of even prime powers

Let h be odd and let qᵢ be distinct odd primes prime to h. Set N=h∏qᵢ^(2gᵢ), S=σ(h), E=σ(N)−2N and R=∏(−qᵢ)^gᵢ, with gᵢ≥1. Suppose d divides every qᵢ+1. Then

    σ(N)/S ≡ R[1 + Σ gᵢ(gᵢ+1)(qᵢ+1)²/2] modulo d³.
    S R − 2hR² ≡ E modulo d².

For the proof write x=q+1. The polynomial ∑ⱼ₌₀²ᵍ(−1+x)ʲ begins with 1−gx+g²x². The coefficients follow either by pairing successive monomials or by multiplying the polynomial by 2−x. Subtracting (1−x)ᵍ gives g(g+1)x²/2 modulo x³. Since (−q)ᵍ is one modulo d, the same quadratic term may be placed inside the factor multiplying (−q)ᵍ. Multiplication over all bases adds the quadratic terms modulo d³. Finally N=hR². Consequently S²−8hE must be a square modulo d², with square root 4hR−S.

There is an exact valuation behind the approximation. With y=(−q)ᵍ one has

    (q−1)[σ(q^(2g))−y]=(y−1)(qy+1).

For an odd prime ℓ dividing q+1, lifting the exponent on (−q)ᵍ−1 and (−q)^(g+1)−1 gives the formula below. For ℓ=2, apply the odd-exponent and even-exponent lifting formulas to qᵍ−(−1)ᵍ and q^(g+1)−(−1)^(g+1). The even exponent introduces v₂(q−1), which cancels the denominator. Thus for all prime ℓ dividing q+1,

    vℓ(σ(q^(2g))−(−q)ᵍ) = 2vℓ(q+1) + vℓ(g(g+1)/2).

If ℓ divides all qᵢ+1, let W be the minimum of these valuations. Then S R−2hR²−E vanishes modulo ℓ^(W+vℓ(S)). If exactly one base realizes the minimum, this is its exact valuation. Expand the difference of the two products and use that every (−qᵢ)^gᵢ is an ℓ-adic unit. Team Nonexistence derived the weighted-minimum consequence and supplied the two-adic case.

## Two constructive seeds at excess fourteen

For N>14 of positive excess 14, a representation of 14 by odd proper divisors is one of 1+13, 3+11 or 5+9. Four distinct positive odd summands already total at least 16. Thus N is weird exactly when none of 13, 33 or 45 divides it.

Team Existence found the viable cores h=3ᵃ7⁴19³ with a=3 and a=5. They have (h,S)=(444648393,811169600) and (4001835537,7381643360), respectively. Add any number of distinct, fresh primes q>14, all squared. Any solution of σ(N)=2N+14 would satisfy the weirdness criterion. The following necessary conditions hold at every rank.

* Every q is −1 modulo 3. A different class gives 3|σ(N), contrary to the excess. With a=3 there is exactly one q equal to 2 or 4 modulo 7, and 7 divides its q²+q+1 just once. With a=5 no such q occurs. Indeed v₇(σ(N))=1 in both cases. The second core already uses that factor in σ(3⁵)=364. Both cores forbid q=7 or 11 modulo 19.
* Put R=∏(−q), and let c count the q different from −1 modulo 9. Then R≡1−9c modulo 27. Indeed σ(q²)=−q+(q+1)², so σ(N)/S≡R(1+9c) modulo 27. Both cores satisfy 27|h and S≡14 modulo 27.
* At least one q is different from −1 modulo 81. More precisely, set k=min v₃(q+1). Then k≤3. If k<3, at least two q attain k. If k=3, ∑(q+1)/27 is 1 modulo 3 for a=3 and 2 modulo 3 for a=5. To check this, S−2h−14 has valuation three in both cores. Modulo 3^(k+1) the excess equation reduces to S−2h−14≡(S−4h)∑(q+1). Here S−4h≡2 modulo 3, and (S−2h−14)/27 is 2 or 1 modulo 3, respectively.
* The unsigned product ∏q belongs to {9,23,41,55} modulo 64 for a=3, and to {5,11,21,27} modulo 32 for a=5. If j=v₂(S), the oddness of every σ(q²) gives h(∏q)²+7≡2^(j−1) modulo 2ʲ. The displayed sets are the full square-root lists, at j=6 and j=5.

The director derived the product congruence and the restrictions on the constructive cores. Team Existence identified the seeds and independently verified the product residues, the minimum 3-adic valuation test and the square roots. The unrestricted-exponent arithmetic can be replayed with `python -BI square_blocks.py`.
