# Obstruction for a sole-3, E=6 first crossing

Assume an odd N has 3 exactly once, E=σ(N)−2N=6, and is of the specified form

    N=3(2W²−1)(2W²+1),  W=2^a3^b.

Then necessarily a≥2 and b≥1. Thus no such N exists when W is odd or twice an odd number. In particular, the associated first-abundance branch is empty for v2(W)≤1. The proof does not need first-abundance inequalities. It does not rule out a≥2.

Put A=2W²−1 and B=2W²+1. The sole-3 hypothesis forces 3|W: otherwise B≡0 (mod 3). Thus b≥1, 3∤AB and gcd(A,B)=1. From σ(N)=2N+6 and σ(3)=4,

    σ(A)σ(B)=6W⁴=2^(4a+1)3^(4b+1).             (1)

Each prime-power factor of N has a 2,3-smooth divisor sum. In particular AB is squarefree, and every q|AB satisfies q+1=2^u3^v. For completeness, here is a proof of squarefreeness. For q≠3 and e even, σ(q^e) is odd; if it is 2,3-smooth it is a power of 3. If q≡−1 (mod 3), it is 1 modulo 3 and exceeds 1. If q≡1 (mod 3), lifting the exponent gives v3(σ(q^e))=v3(e+1), but σ(q^e)>e+1, so it cannot equal 3^v3(e+1). For odd e≥3, the divisor sum has the odd factor 1+q²+⋯+q^(e−1)>1; the same lifting formula gives its 3-adic valuation as v3((e+1)/2), while the factor is larger than (e+1)/2. It cannot be 3-smooth. Hence all exponents are one, and equation (1) then forces q+1 to be 2,3-smooth.

Because A,B>1 are odd and squarefree, σ(A),σ(B) are both even. Equation (1) immediately excludes a=0, since its 2-adic valuation is then 1.

For q|B, 2W²≡−1 (mod q), so −2 is a quadratic residue modulo q and q≡1 or 3 (mod 8). Also q≠3. If q≡1 (mod 3), smoothness of q+1 forces q+1 to be a power of 2, and q≥5 then forces q≡7 (mod 8), a contradiction. Hence every q|B is 2 modulo 3. As B≡1 (mod 3) and B is squarefree, B has an even number of distinct prime factors, at least two. If q|B and v2(q+1)=1, its residue q≡1 or 3 (mod 8) forces q≡1 (mod 8). Writing q+1=2·3^v, this requires v to be even.

Now suppose a=1. Since A≡7 (mod 8), some prime q|A is 7 modulo 8, and contributes at least 3 to v2(σ(A)). Every B-prime contributes at least 1 to v2(σ(B)), and B has at least two such primes. The total in (1) is exactly 5. Equality throughout forces A to have exactly one prime factor, B exactly two prime factors, and each B-prime q to have v2(q+1)=1. Consequently A is prime, and

    v3(σ(A))=v3(A+1)=v3(2W²)=2b,
    v3(σ(B)) is even,

because both B-primes have q+1=2·3^v with v even. But (1) says v3(σ(A)σ(B))=4b+1, an odd number. Contradiction.

## Additional constraints for the remaining a≥2 branch

Here A≡−1 and B≡1 (mod 16). Every q|A has q≡1 or 7 (mod 8), since 2 is a square modulo q. An allowed prime q≡1 (mod 8) has q+1=2·3^(2j), hence q≡1 (mod 16). Consequently A must have at least one prime q≡15 (mod 16); otherwise all its prime factors would be 1 or 7 modulo 16 and their product could not be 15. In particular 16|σ(A). More precisely, the number of A-primes with v2(q+1)=3 is even, because A has an odd number of 7 modulo 8 factors and 7≡−9 (mod 16). Thus, if there are any such primes, there are at least two, besides a prime with v2(q+1)≥4.

Let t be the number of prime factors q|B with q≡3 (mod 8). Then t is even, and

    v3(σ(B)) ≡ t/2  (mod 2).                              (2)

Indeed a B-prime q≡1 (mod 8) has q+1=2·3^(2j), so q≡1 (mod 16) and contributes an even 3-adic valuation. A B-prime q≡3 (mod 8) has q+1=4·3^v: it is 3 modulo 16 for even v and 11 modulo 16 for odd v. Since 11≡9·3 (mod 16), B≡1 (mod 16) gives 9^(t/2 + o)≡1, where o counts such primes with v odd. Therefore o≡t/2 (mod 2), proving (2). In particular, when t=0 modulo 4 the 3-adic valuation of σ(B) is even, and when t=2 modulo 4 it is odd. These are necessary conditions only; no impossibility follows yet.

## Reproducible necessary-factor checks

The character restriction can be checked independently for any proposed W without constructing subset sums: every prime q|B must be 2 modulo 3 and 1 or 3 modulo 8, with q+1 2,3-smooth, and their count must be even. The stronger conclusion above eliminates all W=2·3^b at once, not merely a finite check. For example W=6 gives B=73, and 73+1 is not 2,3-smooth; W=18 gives B=11·59 and 59+1 has factor 5. These examples illustrate failures, not the proof.

## Boundary

For a≥2 the valuation budget v2(σ(A)σ(B))=4a+1 permits additional prime factors and no contradiction has been established here. There is no asserted actual weird candidate, general E=6 impossibility, or complete odd first-abundance proof.
