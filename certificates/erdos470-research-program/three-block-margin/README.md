# How close can three contributing prime powers get to abundance?

For an odd integer n, a contributing block is an exact prime power p^e in n for which σ(p^e) has an odd prime factor. Every remaining block is a Mersenne prime occurring once. Set δ = 174243892451 / 10²⁴. Every deficient odd n with at most three contributing blocks satisfies

    2 − σ(n)/n > δ.

An explicit deficient integer in this class has gap below 174243892452 / 10²⁴. This brackets the infimum to width 10⁻²⁴. There is no bound on the total number of distinct primes or the exponents. The [earlier three-block classification](../four-contributing-blocks/README.md) establishes that every abundant member is semiperfect. Together the results imply that, in a hypothetical odd weird number with exactly four contributing blocks, **every non-Mersenne prime base is at most 11,478,164,151,793**. A Mersenne base that repeats must have square less than 2/δ. There are seven possible repeating Mersennes, from 3 through 524287. An arbitrary number of first-power Mersenne primes is still allowed.

Team Nonexistence established the uniform gap using a 10⁻¹³ threshold. The director independently reconstructed the contributing-block certificates, derived the stronger one-sided bound and found the near-extremal integer. Team Nonexistence cross-checked the stronger threshold. The earlier two-block certificate set is Team Existence's. Dot has a separate referee assignment. [Team proof](../four-contributing-blocks/team/three-block-uniform-margin.md)

## Proof and reproduction

Write I(n)=σ(n)/n. An odd deficient n has no abundant or perfect divisor. Apply the divisor certificates from the preceding classification. The body verifier recomputes the maxima by splitting exponent boxes along the multiples of each certified divisor. It verifies the one-base bounds, all 518 mixed roots, the 25,644 three-ordinary-prime roots in the finite part, and every first omitted ordinary-prime edge. The smallest gap in the finite three-ordinary body exceeds 1.21 × 10⁻¹². The smallest gap at an omitted edge exceeds 1.95 × 10⁻¹³. The previous two-block gap exceeds 10⁻⁷. The upper certificate for the omitted Mersenne tail allows every index above the finite bound.

The two long ranges have ordinary primes (5,q,r) with q=59 or 109 and r>10000. The projection verifier forms all exponent subintervals cut by the earlier witnesses, tries all eligible small Mersenne masks, and bounds the remaining Mersenne product. Any box reaching 2−δ contains first-power 3,7,31. For q=59 the exponent of 5 is 2 or 5 and that of q is at least 2. For q=109 either the exponent of 5 is 5 or it is at least 6 and q occurs once. The independent maximal-box and projection routines deliberately overcount whenever constraints are discarded.

The last verifier enumerates all admissible Mersenne lengths through 126 by Lucas–Lehmer. Their unenumerated product is at most 1/(1−2⁻¹²⁶) since the sum of 2⁻ʲ over j≥127 is 2⁻¹²⁶. Replace a prime-power index by its saturation p/(p−1) when p^(e+1)≥2¹²⁰. Each of at most three replacements introduces relative loss at most 2⁻¹²⁰ when passing back to the actual index. The rational inequalities in the verifier show that an actual index in [2−δ,2) must project into [L,H], with L=2−δ−2⁻¹¹⁰ and H=2+2⁻¹¹⁰. For the old-block subtotal A, use 1+1/r ≤ I(r^e) ≤ r/(r−1). After the whole-range tests, A<L and all candidate primes lie between A/(H−A) and L/(L−A), inclusive. The script checks every integer in those ranges for primality and every exponent class at each admissible prime. There are 5040 final exponent tests. None enters [L,H].

For the upper side of the bracket take 5⁵ · 109 · 10030973³ and multiply by the singleton Mersenne primes with lengths 2,3,5,7,13,17,61,89,107. Direct integer division gives δ < (2n−σ(n))/n < 174243892452 / 10²⁴. The lower bound on the infimum is inclusive even though each integer satisfies a strict bound.

Finally, removing an ordinary prime power from a four-contributor weird integer N leaves a deficient divisor, since a semiperfect divisor would make N semiperfect. The index lost is less than p/(p−1), so 2<(2−δ)p/(p−1) and p<2/δ. Reducing a repeated Mersenne to exponent one loses a factor less than p²/(p²−1), yielding p²<2/δ. More generally, remove or reduce a set of contributors leaving at most three. The sum of 1/p for the removed ordinary blocks and 1/p² for the reduced Mersennes exceeds δ/2. This follows from the product inequality ∏(1−u)≥1−Σu.

Run from this directory with Python 3 and assertions enabled.

```sh
python check_body.py ../four-contributing-blocks/team ../fifty-divisors/mersenne-all-excess.json
python projections.py ../fifty-divisors/mersenne-all-excess.json
python proximity.py
```

[Body receipt](body.txt) · [Projections and explicit integer](projections.txt) · [Long-range proof receipt](proximity.txt) · [Independent collaborator results](collaborators.md)
