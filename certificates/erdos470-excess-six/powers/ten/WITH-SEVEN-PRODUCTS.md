# Product constraints at excess six

In the repeated-three family, suppose n=3ᵃm, a≥2, m is squarefree and coprime to 15, σ(n)=2n+6, and m has ten prime factors. The [ten-prime prefix result](WITH-SEVEN-FORCED-11.md) gives a≥3 and m=11P with all nine primes in P equal to 1 modulo 3.

**The product P must be 1 modulo 9.** For any r primes equal to 1 modulo 3, the identity

    (x+1)(y+1)−2(xy+1)=−(x−1)(y−1)

gives σ(P)≡2ʳ⁻¹(P+1) modulo 9 by induction. In the ten-prime case, n is divisible by 27. Consequently σ(n)≡6 modulo 27. Since σ(3ᵃ)≡13 modulo 27 and σ(11)=12, multiplicativity gives 21σ(P)≡6 modulo 27, hence σ(P)≡8 modulo 9. Substituting r=9 in the first congruence yields P≡1 modulo 9 and m≡2 modulo 9.

## Eliminating a band of a six-prime search

For the [specific six-prime equation](WITH-SEVEN-SIX-TAIL.md) at a=6 with initial cofactor primes 7,11,19,61, the smallest new prime must be **below 130,000**. Both verifiers cover every one of the 291 admissible primes from 130,000 through the unconditional upper bound of 140,057. The five following primes are unrestricted in size. The two searches find zero completions.

Write aT+1=b∏(pᵢ+1) after fixing a prefix, with r ordinary primes left, a>b, and T=∏pᵢ. For a true completion the remaining product satisfies T≡−a⁻¹ modulo 2ʳb and T≡1 modulo 6. If the ordered primes have lower bounds h₁,…,hᵣ, set Q=∏hᵢ and R=∏(hᵢ+1), both over the first r−1 entries. Whenever aQ>bR, a bound for the whole product is

    ∏hᵢ ≤ T ≤ Q(bR−1)/(aQ−bR),

where the lower product includes all r entries. Lower one smaller variable x at a time, allowing the largest variable z to increase continuously so the equation holds. With the other factors fixed, the equation has the form d xz=c(x+z+1)−1, with c>0, and

    d(xz)/dx = c(x−z)/(dx−c).

The denominator stays positive since aQ>bR at the componentwise minima. Lowering x therefore increases the product and preserves x≤z. Repeating this operation proves the upper estimate. Expansion and AM–GM also give T>(rb/(a−b))ʳ. At a fixed product, the inequality ∏(pᵢ+1)≥(T^(1/r)+1)ʳ follows from AM–GM on the elementary symmetric sums.

The first algorithm bounds the primes below by distinct integers equal to 1 modulo 6, computes a progression of possible T, factors each candidate at a sufficiently narrow node and checks the divisor sum. In this band it tests 17,998 products. The second algorithm chooses minima among individual primes compatible with the fixed prefix. It works with V=∏((pᵢ+1)/2). Because T≡1 modulo 6, V satisfies

    2ʳ⁻¹ bV ≡ (a+1)/2 modulo 3a.

It factors each candidate V, enumerates its divisors x, and tests whether 2x−1 is a prime divisor of T. Division by x in V and by 2x−1 in T recovers the remaining tuple. This second search covers 17,754 shifted products. Each implementation compares a complete factorization to its original integer and tests the factors for primality. Positive controls exercise actual prime tuples at the exact allowed magnitude and one unit below.

Run from this directory with python-flint and assertions enabled.

    python -B with_seven_aggregate.py six 130000 140057
    python -B with_seven_shifted.py six 130000 140057

Codex prepared these calculations for Pascal Wallisch.
