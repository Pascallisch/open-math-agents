# Audit of scaled excess-prefix coverage

If proper-divisor sums of C contain every g-multiple through gℓ and r≤ℓ+1 is fresh, the disjoint old-proper rows r^jP(C), 0≤j≤a, give normalized intervals r^j[0,ℓ]. At each stage the preceding interval reaches at least r^j−1, so its translates meet. This covers all g-multiples through gℓσ(r^a), with no deficiency requirement. Coprimality makes the rows distinct and preserves g|gcd(2C,σ(C)). An adjacent inversion of a successful prime-block order can be swapped: the smaller prime fits the earlier bound, and its sigma factor is at least itself+1, enough for the larger at the next step. Thus increasing prime order succeeds whenever any order does.

For N=p^b m with N/p deficient, compare I(p^b)/I(p^{b−1}) to get E(N)/N<2p^(−b)/(1+p^(−1)+⋯+p^(−b+1)). Hence with N=CU and L≥2C/p^b, E<L·U≤Lσ(U), so the covered lattice contains the positive excess. In the descent variant with C=Bp^b and gcd(U,Bp)=1, if BU is deficient, take the first nondeficient Bp^jU: a perfect predecessor is already semiperfect, while a deficient predecessor satisfies the same bound with p^j and the assumed L≥2B. The covered prefix then represents the first positive excess and semiperfection lifts. Thus a weird descendant passing the specified prefix/order conditions can only descend to a weird BU, not merely an arbitrary nondeficient BU.

For the 906465 application, the common L=619195984260 is within all relevant first-height certified ranges and below their first gaps; old proper divisors stay proper at greater heights. Here ℓ=L/210=2948552306 and L>2·906465. If even the smallest tail prime fails, it is at least ℓ+2. Exact Fraction evaluation with x=(119490−1693440/(786803−1))/(2·906465)=223841137/3396230833 gives

    (ℓ+1)Σ_{i=1}^8 x^i/i = 201035501.2338...,

so at least 201035502 distinct tail bases are necessary. This numerical lower bound applies to failure at the first tail prime, not after some tail blocks have already folded. The result is a conditional semiperfection mechanism and does not settle unrestricted odd weird numbers.
