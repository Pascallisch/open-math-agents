# A repaired step can preserve the full excess lattice without preserving its fringe

Director, following Duet's cap-edge work and the independently checked moving-core digit theorem. [Independent audit](residue-safe-repair-audit.md) by Team Nonexistence confirms both directions and the ordered arbitrary-rank consequence. This is a sufficient condition for semiperfection on ordered classes of extensions at arbitrary rank and exponents, and a finite exact diagnostic for an individual step.

Use H, s=σ(H)−H, F, low hole set Z, and the fresh prime q in the [analytic near-cap band](../hundredseventysecond/analytic-three-spacing.md), with spacing parameter d=2. Put δ=s−q, α=H−q. Let K_j={c: J(c)={j}} for j=0,1,2 using the digit rules of that proof. Define

    U={c∈[0,q−1]: c∉P(H)},     A=U ∪ (q+K_2),
    T= ⋃_{j=0}^2 (qj+K_j).

For **every** k≥1, the exact low (below midpoint) hole set Z_k of Hq^k satisfies

    Z_0=Z,         Z_k = A ∪ (q Z_(k−1) + T).

This also holds when T is empty. The exact replacement-anchor proof already shows that an interior missing sum qv+c is equivalent to a unique digit j and an old lower hole y=v−j. The condition y+j≥2 is now automatic, because every lower hole y is at least two. The two low quotient blocks are U and q+K_2 exactly. The crude centers of that proof separate all these lower holes from their reflections. This gives a finite graph modulo any chosen modulus: affine transitions r→qr+t for t∈T, plus the constant source residues A. The lower hole residues for each height are exact, so absence of a given residue has a finite-state certificate even if the number of actual holes grows exponentially.

## Exact modulo-three protection criterion for this band

Assume 3 divides both H and σ(H), so s≡0 mod3. Suppose the old holes avoid multiples of 3 and impose the following one-sided condition on the old low holes:

    every z in Z with z>δ satisfies z≡q (mod 3).

The entire proper-divisor sumset of Hq^k contains **every multiple of three in its range** at any positive height if and only if this condition holds. Indeed 3∤q (freshness), α≡δ≡−q and α+δ≡q mod3. The singleton K_2 consists exactly of z∈Z with z>δ or δ−z∈Z. For the latter case the two holes are nonzero modulo three with sum −q, hence both are q modulo three. Thus K_2≡q. The high singleton K_1 occurs at c=s−z with z>δ, hence c≡−q. For c∈K_0 on the left of α, c=α+δ−z with z>δ, hence c≡0. On the right, c=α+z where either z>δ or δ−z∈Z (otherwise j=2 would occur), so c≡0. Therefore every t∈T is a multiple of three, since 2q+q=0 modulo three. The source A avoids zero: U is a subset of the old holes and q+K_2≡2q. Induction on the exact recurrence shows the lower holes avoid zero. Reflection preserves this since the full proper sum S_k is divisible by three. Conversely, if some z>δ has z≢q, then z≡−q because the old holes avoid zero. It belongs to K_2, so q+z is a missing multiple of three in the quotient-one block at every height. This proves necessity at each height, not only failure somewhere in the orbit.

This is stronger than requiring the old holes to remain exactly unchanged. For d=2 the old protected low hole set can be tested using only a threshold: δ must be at least the largest low hole of the residue class not equal to q modulo three, with empty class harmless. To update this threshold without enumerating the enlarged hole set, use the exact affine recurrence on the maximum in each nonzero residue class. For a nonempty T in a protected step, each output class r has maximal lower hole equal to the maximum of (i) the largest A in class r and (ii) q times the previous largest lower hole in q^(-1)r, plus max T, omitting any empty term. If T is empty the maxima come just from A. In a changing protected step with both nonzero old residue classes populated, the second term always dominates, because the old maximum in either class is at least two and max T=2q+max K₂. Thus at height k the two maxima are q^k times the original maxima in class q^(−k)r, plus (2q+max K₂)(q^k−1)/(q−1).

## Arbitrary-rank implication and limits

Start from an odd deficient H with 3|gcd(H,σ(H)), whose proper-divisor sums contain all multiples of three in their range and whose holes have the required spacing and center. Follow an ordering of coprime fresh prime powers, staying deficient until a first abundant step. At each step either the prior whole-cap center retention theorem applies, or the new band and residue criterion apply. In the first kind of step, there are no new low holes below F, so the 3-lattice is retained by the center and reflection. In the second kind use the result above and the exact new anchor. Any abundant product obtained this way is semiperfect, since its actual excess E=σ(N)−2N is a positive multiple of three and is strictly less than the total proper divisor sum. Its descendants are semiperfect by scaling any existing representation. No bound on step count, height or core size is assumed. The result does **not** force an arbitrary support to admit such an order; unsafe repaired steps, low-deficiency exits and jumps beyond s remain.

There is also an exact 105-lattice test for the seed 906465. Since 105 divides both H and σ(H), reflection preserves divisibility by 105. In this odd family σ(Hq^k) is even and Hq^k is odd, so S_k≡105 mod210. A low 105-multiple hole therefore also certifies a missing multiple of 210 on one side. This is a loss of the blanket lattice property, never an assertion that the actual excess is missing.

At H=906465 all 15 over-cap primes through s=786975 are in the repaired band. Five preserve their old fringe. Six additional primes, 786829, 786889, 786901, 786931, 786937 and 786949, change the fringe but satisfy the modulo-three criterion (all have q≡1 mod3, δ≥17 and the old holes above 17 are 1 mod3). Thus 11 of the 15 preserve the full 105-lattice at every height. A finite exact orbit test exhibits genuine low 105-multiple holes for the four other primes 786887, 786941, 786959 and 786971 (first heights 2,2,2,1 respectively). The four failures do not produce odd weird numbers. In fact the corresponding Hq^k controls are deficient. The raw [orbit test](orbit-test.py) and [independent radix residue graph and direct coin checks](check-residue-independent.py) verify the proofs and give literal low 105-multiple holes and full 210-multiple holes for the four failures.
