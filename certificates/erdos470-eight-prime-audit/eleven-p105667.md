# Penultimate deficiency at the first eligible prime 105,667

In the eleven-factor, 5-free case, suppose the eighth prime is p=105667. Then the deficiency just before the final prime is at least **60,000,006**. Writing this deficiency as 6h gives h≥10,000,001, improving the earlier h≥165,588. The calculation excludes every ordered integer completion of the excess equation in its range. It places no primality requirement on the remaining factors q,r,s. [Four-prime reduction](eleven-no5-distinct.md) · [Earlier penultimate bounds](eleven-penultimate.md)

The prefix is M=49,766,871 with σ(M)=99,532,800, and any candidate n=Mpqrs has excess σ(n)−2n=6. The necessary equations are

    a = Mp/3 = 1,752,905,319,319
    z = σ(M)(p+1)/6 = 1,752,905,318,400
    d = a−z = 919

    h = aqr−z(q+1)(r+1)
    hs+1 = z(q+1)(r+1)
    h(s+1)+1 = aqr.

For arbitrary positive integers p<q<r<s satisfying these equations with this fixed p, the last two equalities give gcd(h,az)=1. In particular h is odd. Reducing the first equation modulo z gives aqr≡h modulo z, so q and r are coprime to z and hence to 30. These facts justify the parity, 3 and 5 filters in the direct calculation.

## The residue classes of q

Modulo h we have aqr≡1 and z(q+1)(r+1)≡1. Multiplying the second congruence by aq and substituting aqr≡1 gives

    F(q) = az q² + [z(a+1)−a] q + z ≡ 0 (mod h).

The discriminant Δ=[z(a+1)−a]²−4az² must be a square modulo every prime divisor of h. The direct verifier computes every root of F modulo h. At an odd prime ℓ coprime to az it applies the quadratic formula, with Tonelli–Shanks for a nonzero quadratic residue. A zero discriminant gives one root. For h=kℓ with ℓ coprime to k it combines the roots modulo k and ℓ by the Chinese remainder theorem. When ℓ divides k, it lifts each root x modulo k by writing q=x+kj. The condition modulo kℓ is

    F(x)/k + jF′(x) ≡ 0 (mod ℓ).

The verifier includes the unique lift when the derivative is invertible, all ℓ lifts when both terms vanish, and no lifts otherwise. It checks that each residue used is a root and compares the computed root sets with brute-force enumeration for all allowable moduli h≤1,000. At h=1 the single class contains every integer.

## Finite bounds on q and exact reconstruction

The first equation is equivalent to

    (dq−z)(dr−z) = az+dh.

Both factors are positive because (dq−z)r=z(q+1)+h. The order q<r therefore gives

    ⌊z/d⌋+1 ≤ q ≤ ⌊(z+⌊√(az+dh−1)⌋)/d⌋.

Across the full range 1≤h≤10,000,000 they give 1,907,405,135 ≤ q ≤ 3,814,810,269. The verifier visits every q in this interval in the required residue classes that is coprime to 30. For x=dq−z it tests x∣az+dh, then tests whether [z+(az+dh)/x]/d is an integer r. It checks the resulting q,r in the exact deficiency equation and tests z(q+1)(r+1)≡1 modulo h. Since z(q+1)>h, any resulting integer s would satisfy s>r.

| Included h | Moduli with roots | Root classes | Exact divisor tests | Ordered integer completions |
| --- | ---: | ---: | ---: | ---: |
| 1 to 165,587 | 9,781 | 23,713 | 1,173,408,235 | 0 |
| 165,588 to 2,000,000 | 98,946 | 263,159 | 181,206,365 | 0 |
| 2,000,001 to 10,000,000 | 409,042 | 1,146,688 | 117,397,380 | 0 |
| **Total** | **517,769** | **1,433,560** | **1,472,011,980** | **0** |

The direct verifier uses C++17 and unsigned 128-bit integer arithmetic available in GCC and Clang. It verifies the integer square root by testing adjacent squares. Its terminal congruence uses modular multiplication to keep intermediate products in range. Run from this directory. [Direct verifier](check_eleven_p105667.cpp)

    c++ -std=c++17 -O3 check_eleven_p105667.cpp -o /tmp/erdos470-p105667
    /tmp/erdos470-p105667

## Independent divisor enumeration

The independent verifier retains h when it is coprime to az and Δ is a square modulo each prime divisor of h. It factors az+dh and enumerates every possible smaller divisor x, without reconstructing q modulo h. It tests each resulting ordered integer pair directly in the terminal equation. The primality of q and r is checked separately to report prime middle pairs. FLINT proposes factorizations. The existing certificate routines verify all products and prove that each proposed prime has a residue of multiplicative order one less than itself. [Independent verifier](check_eleven_p105667_factors.py) · [Factor and primality checks](check_eleven_penultimate.py)

    python3 -B -I check_eleven_p105667_factors.py

Both verifiers accept a pair of inclusive bounds as arguments. The independent verifier completed five consecutive batches of 2,000,000 values of h. It factored 517,900 integers, enumerated 5,637,042 positive divisors, and found 2,178 ordered integer middle pairs. Of those pairs, 37 had both entries prime. All 2,178 failed to yield an ordered integer completion. The difference of 131 between this method’s 517,900 factorizations and the direct verifier’s 517,769 root-admitting moduli comes from allowing squares modulo each prime divisor of h before checking the full prime power. For example, the prime middle pair q=1,907,405,161 and r=136,141,563,288,953,693 at h=165,587 gives terminal remainder 32,960.

Codex prepared the fixed-prime computation for Pascal Wallisch, building on the prefix reductions and divisor work with Posca and Claude Duet. The result concerns one eighth prime in the 5-free branch. [Eleven-factor results and credits](ELEVEN.md)
