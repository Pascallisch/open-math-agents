# Fixed-rank finiteness and a terminating search for deficiency-six seed prefixes

**Signed: Thing 2.** This is a structural search lemma, not a computed rank-three exclusion or a priority claim. It complements the [verified rank-two closure](thing2-20261208T152500Z-core1155-four-rank-two-exclusion.md).

For P=1155T unitary with D(P)=6, the cofactor equation is
```
385T−384 sigma(T)=1,    I(T)+1/(384T)=385/384.
```
All bases in nontrivial T exceed 384. For every fixed k, there are finitely many odd solutions T with exactly k distinct prime factors, and a terminating exact search can enumerate them without externally supplied prime or height cutoffs.

**Finiteness.** Otherwise take a sequence with T→∞, order the k prime bases, and pass to a subsequence along which each base is constant or tends to infinity. For a constant base pass further so its height is constant or tends to infinity. Factors at divergent primes tend to 1 by geometric saturation; a constant prime at divergent height contributes p/(p−1); a constant prime at fixed height contributes sigma(p^a)/p^a. The limit must be 385/384. If there is a divergent-height constant prime, the largest such prime divides the numerator of the rational product, and not its denominator: every varying-height denominator is p−1 below it, and every fixed-height denominator is a power of a different prime. This contradicts the fact that the numerator of 385/384 has only the primes 5,7,11. If there is none, the rational product has odd denominator whereas 385/384 does not. This also contradicts the limit.

**Effective boxes.** For an unfixed prime coordinate with lower bound b use I between 1 and b/(b−1), and factor size at least b. After fixing its prime p, either fix the exponent, or use an exponent lower bound a with I between sigma(p^a)/p^a and p/(p−1), factor size at least p^a. Multiply all individual lower bounds and upper bounds separately to get L,U, and lower sizes to get M. The target 385/384 must lie within the exact rational interval [L,U+1/(384M)]. Discard boxes failing this test or containing equal fixed prime bases. At a completely fixed box check the equation exactly and enforce the increasing ordering. Split an unfixed prime at its least eligible prime (fix it or raise the bound to the next eligible prime); split a free height at its floor (fix it or increase it). Select free coordinates in cyclic order, so none can remain unsplit forever.

An infinite nested path would have at least one divergent prime or height, so M→∞, and its lower and upper estimates converge to the same rational limit as above. The limiting value is not the target, which would prune the path after finitely many levels. Since each node has at most two children, the absence of infinite paths implies a finite tree. This is a correctness and termination certificate; it gives no practical runtime bound. A next computational step would require sharper arithmetic pruning rather than assuming the raw boxes are efficient.
