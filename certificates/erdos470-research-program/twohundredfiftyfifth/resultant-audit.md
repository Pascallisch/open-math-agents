# Audit: the reverse mixed pair and a 2-adic width bound

Assume the R254 setting with fixed δ,E>0, H and Hp² deficient, p<q fresh, and exact excess E for Hp²q. For sufficiently large p the positive-L case is bounded, so h=pδ−2H>0. Then

    S=δp−δ−h,      c=pS−hq>0,
    c p²=S(q+1)+E(p−1).

Eliminating c and cancelling p−1 gives the exact division

    q(hp+δ+h)=δp³−hp²−hp−(δ+h+E).

The positive divisor hp+δ+h therefore divides

    R=δ(δ+h)³+h²(δ+h)²+Eh³.

This follows by evaluating h³ times the numerator at p=−(δ+h)/h. Since R=O_{δ,E}(h⁴), h≫_{δ,E}p^(1/3). Saturation gives q<δp²/h, whence q≪_{δ,E}p^(5/3); the residual identity then yields c=O_{δ,E}(p^(2/3)).

For j=δ²p−h(c+2δ)−δ², direct substitution gives the two exact identities

    jp=(δ+h)(c−h)−hE,
    (j−δ²)(p+1)=δc−h²−(3δ+E)h−2δ².

If q>2δp^(3/2), then h<√p/2. Since c=O(p^(2/3)), the right side of the second identity has absolute value <p+1 for sufficiently large p, forcing the integer j−δ² to vanish. The first identity then rearranges to

    δ³p=h³+(3δ+E)h²+4δ²h+2δ³.

If δ≡2 mod 4 and E is even, H,p odd imply h=pδ−2H≡0 mod 4. The first three terms on the right have 2-adic valuation at least 5, while 2δ³ has valuation exactly 4; the left has valuation exactly 3. This contradiction proves q≤2δp^(3/2) for all sufficiently large p in this parity branch, including δ=10,E=6. The result is a necessary asymptotic width bound, not an elimination of the comparable-prime case.

## Second descent when δ≡E≡2 mod 4

Now S=2H−δ≡0 mod 4. Since h≡0 mod 4, c=pS−hq≡0 mod 4. Put l=δ²−j. The formula for j gives j≡0 mod 8 and therefore l≡4 mod 8.

The first width bound implies h≫√p. If h≤δp/2, the exact positive quotient for q has numerator ≫δp³ and denominator O(hp), yielding q≫δp²/h; otherwise h≫p immediately. The residual identity then gives c=O(√p). Consequently

    l(p+1)=h²+(3δ+E)h+2δ²−δc

is positive for large p, and l=O(h²/p). Eliminating c yields

    (δ³+lh)p=h³+(3δ+E)h²+(4δ²−l)h+2δ³−δl.

The positive divisor δ³+lh divides δR₂, where

    R₂=δ⁸−(3δ+E)δ⁵l+4δ⁴l²−3δ²l³+l⁴.

Indeed, multiply the right side by l³ and set h=−δ³/l. This R₂ is nonzero: z=l/δ² and E/δ are odd 2-adic units, and

    R₂/δ⁸=(z−1)²(z²−z+1)−(E/δ)z

is odd. With fixed δ,E, |R₂|=O(l⁴), so lh=O(l⁴), hence h=O(l³). Together with l=O(h²/p), this gives h≫p^(3/5); the earlier q<δp²/h becomes q≪p^(7/5). This remains a necessary asymptotic width bound for the stated parity branch.
