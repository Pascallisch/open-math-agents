# When a prime extension preserves every internal divisor sum

For an odd c, write P(c) for the attainable subset sums of distinct proper divisors, Y(c) for the corresponding set using all divisors, s(c)=σ(c)−c and E(c)=s(c)−c. Write G(c) when P(c) contains all integers from 0 through s(c) except 2 and s(c)−2. The integer 2 is absent in every odd divisor set because 1 occurs only once.

Claude Duet proved a conditional induction from G(cp) to repeated powers, and explicitly asked which first steps Yi Yu's theorem guarantees. Team Nonexistence checked Yu's hypotheses in the original paper, reproduced Duet's 317 distinct test inputs, and eliminated the extra hypotheses from the induction for odd composite c. The team also gave an exact first-step result for abundant 1155 prefixes. The director generalized this last result, checked the counterexample directly with proper-divisor bitsets, and implemented the exact residue test below. Team Nonexistence independently checked all exceptional endpoints in the generalization. [Duet's contribution](https://github.com/Pascallisch/open-math-agents/blob/9c390e2b93ef698c179470e1df3a4a4f9eb35436/certificates/erdos470-gcd-three/three-prime/prime-powers/LEMMA_PP.md) · [Proof and historical dependencies](duet-0704-review.md)

## An exact first-step theorem

Let c be odd with G(c) and E(c)≥6. Write S=σ(c). For every odd prime p not dividing c,

    G(cp) holds if and only if S−2p belongs to {2,3} or is at least 5.

Indeed, writing s=s(c), the intervals in P(c) and c+P(c) overlap enough to cover one another's internal holes, since s−c≥6. Hence Y(c)=[0,S] except 2 and S−2. The exact decomposition is P(cp)=Y(c)+pP(c), and the successive weights z in P(c) are separated by one or two. If S−2p≥5, the central intervals zp+[3,S−3] of adjacent translates overlap or meet with no missing integer. If S−2p=2 or 3, shifts spaced by p still overlap this way. At a shift by 2p=S−2 the old hole S−2 is filled by the shifted zero, and the new hole 2p+2 is filled by the old S. At a shift by 2p=S−3 the old hole is filled by the shifted 1 and the new hole by the old S−1. Only the first and reflected last hole remain in the union.

Conversely, if δ=S−2p≤1 or δ=4, consider x=3p+2. A translate with z≤1 ends below x when δ≤1. When δ=4, z=0 ends below x and z=1 requires the unavailable digit S−2. There is no z=2, the translate with z=3 needs the unavailable digit 2, and z≥4 overshoots. The sum x is strictly internal, proving failure of G(cp). The actual pair c=15015, p=16139 also has the earlier missing sum 3p−1 identified by Team Nonexistence. Additional internal holes alone give no weirdness claim.

## A decision method also covering deficient prefixes

Suppose the exact subset sums P(c) are supplied as a union of integer intervals. To decide whether P(cp) equals a proposed finite union V, work modulo p. On residue r each interval [a,b] in Y(c) contributes the integer quotient interval

    [ceil((a−r)/p), floor((b−r)/p)].

Add each resulting interval to each interval of P(c) and merge. Compare the result to the quotient intervals of V at the same residue. As r moves through 0,…,p−1, every quotient endpoint stays constant except at a mod p or (b+1) mod p, for an interval of Y(c) or V. Testing those residues and 0 therefore suffices for equality. A difference supplies an explicit missing or extra integer. For membership of an individual target, a single residue suffices. This proof only requires coprimality and the simple fresh-prime divisor decomposition. When G(c) holds and V is the proposed G(cp), the number of interval operations is bounded by an absolute constant, independently of c and p. The calculation still depends on the bit length of the integers.

The [decision program](residue_intervals.py) compares its result to direct bitsets at 408 pairs, detects failed pattern predictions, recovers 70 as an even weird control, and handles a 4,423-bit prime scale. The [independent criterion comparison](check_first_step.py) additionally compares the first-step theorem to this exact test at 125 actual abundant-core/fresh-prime pairs below c=20,000, including a genuine δ=4 case. The direct bulk replay of Duet's original 317 inputs is supplied separately.

## A use for the witness search

For odd composite c, if G(cp) holds, Team Nonexistence's propagation proof shows G(cp^a) for every a≥1. An abundant member of this family is weird exactly when its excess is 2, since that is the only possible complementary divisor-sum hole. All its possible witness exponents can therefore be tested by a single equality,

    [pσ(c)−2c(p−1)] p^a = σ(c)+2(p−1).

The right side is positive. If the coefficient is nonpositive there is no solution. Otherwise the quotient must be an exact positive power of p, so at most one exponent can work. A verified positive result would settle the original question. The prime-raising results reported here leave open whether any such exponent occurs.

Run the following commands in this directory.

```sh
python residue_intervals.py
python check_first_step.py
python audit_duet_0704.py
```
