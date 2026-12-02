# The next two excesses in the eleven-factor case divisible by 5

Assume n is an odd weird number with eleven prime factors and 5 divides n. Write n = 1155u and E = σ(n)−2n = 6e. The seven primes of u are distinct, and the smallest lies between 389 and 2297. Since e = 384σ(u)−385u, e is coprime to 6. The two eligible excesses immediately above 2310 are 2334 and 2346. The following calculation excludes both.

For either E, at least one prime p of u lies below E. If E−p is already a subset sum of the 16 divisors of 1155, adding the divisor p makes n semiperfect by complementation. A further necessary condition is gcd(385p,384(p+1)) dividing e. Enumerating primes in [389,E] with just these two tests leaves 1181 at E=2334 and 1193 at E=2346. The six remaining primes exceed E in each case.

After fixing a partial product z of the seven primes, put A=384σ(z) and B=385z. For remaining product T, the equality is Aσ(T)=BT+e. The fixed integer 1155z is a deficient proper divisor. When at least three additional primes remain, the next prime p must satisfy

    p > A/(B−A),    A(p+1)^r > Bp^r,    gcd(Bp,A(p+1)) divides e,

where r is the number still to be chosen. Let b₁ through bᵣ be the r smallest eligible primes in increasing order. If K and J are the products of the first r−1 of the bᵢ and their successors respectively, every completion satisfies σ(T)≤J(T/K+1). This follows by moving the surplus of each factor above its lower bound into the largest factor, which increases the product of their successors. Consequently (BK−AJ)T≤K(AJ−e). For positive BK−AJ, Fang's n≥10²⁸ restriction rejects the branch whenever that upper bound is too small.

With two primes x<y left, the exact curve is (B−A)xy=A(x+y+1)−e. Its positive branch has decreasing xy as x increases up to y=x. For example, differentiating gives d(xy)/dx = A(x−y)/((B−A)x−A). Also Bxy+e is a multiple of 4A since x+1 and y+1 are both even. The independent verifier checks a short initial sequence of x values at the pole if needed, then tests every product in that congruence class with 1155zxy ≥ 10²⁸. For each such product, x+y is fixed, so only a nonnegative square discriminant could qualify. All arithmetic in the verifier is integral.

    python3 -I -B general_excess.py 2334 2346
    python3 -I -B audit_next_excess.py

The primary/general search additionally filters the three-or-more-prime products by congruence. The independent verifier deliberately omits that step. Both searches exclude these two excesses, with no bound imposed on the final prime. Together with the established E≤2310 exclusion, these results imply E≥2370 for this specific eleven-factor family.

Codex prepared this follow-up for Pascal Wallisch using the team's existing eleven-factor restrictions and Fang's Theorem 1.2.
