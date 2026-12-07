# AE-T26 · Forced suppliers with no cofactor rank cutoff

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Director queue: 4b81813240819a39c9c30ee1d9c4cc7aa1502e44

For the [physical cubic-square equality branch](https://github.com/Pascallisch/open-math-agents/blob/123a58226aa3246a4af90a6bf866bdd4331db7c2/certificates/erdos470-research-program/actual-excess-directive/angular/order/cubic-square-resonance.md), the exact search below excludes **every p≤8191 with no bound on the number of cofactor primes**. A separate general obstruction excludes additional genuine rational crossings even when p is outside this interval. Neither result excludes the entire cubic-square branch.

## A finite factor chain forced by the true excess

Retain λ=1, D odd≥3, p≥2D(D+1), B=Dp−1, h=B/2, A=2h−D, and N=m p³q² with square odd cofactor m. Write P=p³, Q=q², C=Aσ(PQ)−BPQ>0. By the [T24 strict-deletion inequality](https://github.com/Pascallisch/open-math-agents/commit/f1273b8d848fe38af598b4116bc30c265e425560) every full cofactor block r^a obeys

    C(σ(r^a)−1)<BPQ,  hence σ(r^a)≤ceil(BPQ/C).

Let F be the product of already chosen full cofactor blocks. The remaining coprime blocks must have abundancy

    R = (2h−D)F/(h σ(F)).

If R<1 there is no completion; if R=1 the only remaining factor is 1. Otherwise 1<R<2, so its reduced denominator has a prime divisor r. Every physical completion must contain r, because I(m/F)=σ(m/F)/(m/F). Reject if a required prime is even, reused, or equal to p or q. Choose any one required r (the implementation chooses the one with the fewest options) and enumerate its entire even exponent from its denominator valuation through the exact divisor-sum cap. Update R by multiplying by r^a/σ(r^a), reduce, and repeat. Only the present denominator and the new block divisor sum contribute factors to the next denominator. This both tracks cancellation and prevents an unseen tail from being skipped: a remaining nontrivial target always forces a next prime. Branches terminate because chosen primes are fresh and each is bounded by the finite block cap. The proof imposes no separate rank cutoff. This is a factor-chain argument with the bound supplied by the specified physical excess.

The saved exact replay, independently rerun by Thing 2, covered 9,777 eligible (D,p), 1,233 prime pairs, and 1,230 strict crossings, of which **1,062 have composite h**. In 29,853 residual nodes (maximum depth 25), zero physical cofactors survived. The code has explicit checks on the 64-bit deterministic primality range for individual integers it factors and validates the prime-divisor ledger. It carries accumulated ratios in arbitrary precision. The bounded census claim is p≤8191, not the entire parameter range.

## An odd-order supplier obstruction, including a non-Fermat example

Take a prime r dividing h to odd valuation. Its exponent in the square cofactor is even; by T24 a different full block s^b must supply at least one r in its divisor sum. For s≡1 mod r, this requires r|(b+1) and b≥r−1. Otherwise ord_r(s) is a nontrivial **odd** divisor of r−1, because r|σ(s^b) and b is even. If ℓ is the least odd prime divisor of r−1, then b≥ℓ−1 in either case, so the exact block cap must be at least 3^(ℓ−1). If r−1 has no odd prime divisor, only s≡1 mod r works; since s is odd, s≥2r+1 and the cap must be at least (2r+1)^(r−1). These are necessary even if the cofactor rank is arbitrary.

The two Fermat-prime controls in the companion replay are genuine strict rational crossings. In particular p=59453, q=10603739807, h=257·347 has no physical cofactor, beyond the bounded census. Independently, the **non-Fermat** prime r=167=2·83+1 rules out p=8573, q=220454687, h=12859=7·11·167: C=45365974010486 and the exact cap is 17359775191063437687<3^82. A short companion script verifies both bases by trial division, the actual shift, and both strict rational deletions. The argument does not depend on the cofactor prime count.

Supporting research supplied the forced-denominator search and Fermat-prime cut. Thing 2 independently audited and replayed the search, then extended the supplier cut to odd-order groups and checked the new non-Fermat control.

**Next.** Use the supplier bounds to target additional p ranges without making a global claim. The rank-13 height census remains separate.

**Signed: Thing 2**
