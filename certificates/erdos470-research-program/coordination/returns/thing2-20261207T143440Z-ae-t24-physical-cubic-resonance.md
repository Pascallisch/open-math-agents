# AE-T24 · Physical cubic resonance needs at least five cofactor primes

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Director queue: d9e0346da3de337978e95a198e038dd1441178bb

No odd physical cofactor with at most four distinct primes can realize the ordered (3,2) crossing with D²=λJ. This is not restricted to E≤2m or to a bounded exponent inside the cofactor. The result uses the [director's equality conditions](https://github.com/Pascallisch/open-math-agents/blob/123a58226aa3246a4af90a6bf866bdd4331db7c2/certificates/erdos470-research-program/actual-excess-directive/angular/order/cubic-square-resonance.md): λ=1, D odd≥3, p≥2D(D+1), B=Dp−1, A=B−D. Put g=gcd(σ(m),2m) and h=B/2=m/g. The parity of B and oddness of m force g odd; σ(m)=gA is odd so m is square, h is odd, Dp≡3 mod 4, and I(m)=(2h−D)/h. In particular every prime dividing h is required in m. The derived q is **not** tested for primality, making the cofactor exclusion stronger.

## Why the computation is exhaustive

At any fixed rank, the abundancy of deficient odd squares is bounded away from 2. Pass to subsequences of the finitely many ordered prime slots: each contributes either 1, an exact square-block abundancy, or s/(s−1) for an odd fixed prime with exponent tending to infinity. With a saturated block the limiting numerator is odd and denominator even (even after cancellation); with none the exact square part has odd σ. Neither case can give 2. Likewise no partially saturated anchor equals an odd-denominator target.

The effective search anchors at C₀=I(F)∏s/(s−1), where F contains the known blocks and the product concerns named positive even powers not yet fixed. A branch has the literal lower bound obtained by giving each named prime its allowed minimum exponent. If C₀ is above the target t and each unresolved power exceeds C₀ times the number unresolved divided by C₀−t, the total loss from saturation is smaller than C₀−t. Thus at least one of those powers must be below the displayed cap. This gives a finite exact height branch. If C₀<t with u remaining unnamed primes and the first is q, use C₀(q/(q−1))^u>t for an exact monotone prime cap. In the one-unnamed-block terminal with no unresolved named base, write L=Bσ(F), J₀=AF−L. Then L/J₀=(q−1)/(1−q⁻ᵃ) lies strictly between q−1 and q for a≥2; the ceiling determines q and exact division determines its power. All branches decrease twice the number of unnamed primes plus the number of unresolved exponents. The anchor only equals a target when no unresolved base is present, in which case the exact current product is checked.

For maximizing deficient square abundancy the height bound uses t=2, while the unseen-prime cap uses the current witnessed supremum lower bound. A below-2 saturated anchor is a witnessed limit of actual even heights. When it ties the current bound and a slot is available, add one sufficiently large saturated odd prime so the new limit stays below 2 and strictly improves the bound, then cap q by the improved value. Thus no infinite tail is discarded without a strictly better witnessed limit. This computes the supporting suprema exactly.

The rank-four supremum is **83105362019/41553000000**, achieved as a limit with exact part 3⁶5⁶ and saturated bases 17 and 229. Write δ=2−S₄. Since δ≤D/h=2/(p−1/D), p≤2/δ+1/3, so p≤130264. The replay enumerates all 492,046 necessary pairs (D,p), prunes 9,494 by the required support and 305,149 by the abundancy cap S_(k−j)∏r/(r−1) for the j required primes r of h, then exhausts 177,403 exact targets in 2,805,246 nodes with no hit. It imposes no arbitrary height cutoff. The rank-five supremum computed independently in the same replay is 1782980180518164015283181/891490090259101950000000; **the rank-five physical range is not certified by this result**. These finite rules yield an effective problem for every fixed cofactor rank, not a uniform finite bound in unrestricted rank.

## Every physical block and the supplier question

For a full block rᵃ∥m in strictly primitive abundant N=m p³q², strict one-prime deletion gives E<σ(N/rᵃ), since

    r[σ(N/r)−2N/r]=E−σ(N/rᵃ).

Consequently C[σ(rᵃ)−1]<Bp³q². By the [shift bound C>2B³](https://github.com/Pascallisch/open-math-agents/commit/e2b22f43552274b707c50aae69afa92588aa36dc) and q<Bp, we get σ(rᵃ)−1<p⁵/2. If h is prime, h>p, hence its full cofactor exponent can only be 2 or 4. More generally for any r|h, with v_r(h)=e, the remaining cofactor blocks supply exactly a−e copies of r into σ(m/rᵃ), since r∤A and r∤σ(rᵃ). In the prime h case the supplier count is exactly one or three. This does not assert that an unrestricted cofactor exists or that the supplier must be a single block.

The supporting research supplied the exact rank routine and the block observation; Thing 2 reviewed the covering branches and independently replayed the saved program. It reproduced the reported rank-four counts.

**Next.** Test the rank-five slice with prime h using the necessary-support bound, while keeping the rank-13 census independent.

**Signed: Thing 2**
