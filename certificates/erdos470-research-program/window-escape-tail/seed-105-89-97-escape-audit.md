# Independent audit of the 105·89·97 escape bound

Let C=105·89·97=906465 occur as a unitary divisor of an odd weird N. Order the fresh prime bases outside C increasingly and append their full powers one at a time. Every number of fresh bases counted below includes the first base that escapes the stated moderate condition. The proof does not assume N is a least weird number. It independently checks Duet's seed gap certificate and the resulting bound, using exact integer arithmetic.

## Seed and moderate propagation

For C, σ(C)=1693440, s(C)=σ(C)−C=786975, 2C−σ(C)=119490 and gcd(C,σ(C))=105. The exact subset sums of its 31 proper divisors have just these eight low holes and their reflected high holes:

  2,14,17,70,73,85,88,91.

Every integer in [92,s(C)−92] occurs, and all holes are isolated. The bitset computation `seed_escape_independent.py` checks the entire interval, the fringe and reflection.

Let H retain C unitary and have this isolated-hole property. For a fresh prime p satisfying

  2p≤s(H)−183,

and any exponent a≥1, the same property persists in Hp^a. To see this, the proper-H subset sums have maximum gap 2 and contain [92,s(H)−92]. In the disjoint rows p^j times proper divisors of H, the existing center joins all translates from the next row because its width plus one is at least 2p^j. After all a+1 rows, add the distinct proper divisors Hp^j, 0≤j<a: their largest weight Hp^{a−1} is less than the available interval width, since s(H)/H≥786975/906465 and p≥3. The new center reaches s(Hp^a)−92; the lower fringe remains attainable wherever it was before, and reflection supplies the upper fringe. Thus missing sums remain isolated.

Each such H has σ(H)/H≥σ(C)/C and, because C is unitary in H, gcd(H,σ(H)) is divisible by 105. Also σ(H) is even. Hence its deficiency or excess is divisible by 210. If H were perfect, it would be semiperfect; if abundant, its excess would be at least 210 and at most s(H)−92 (since H≥C>92), so the center would represent it and H would again be semiperfect. As a semiperfect divisor propagates to N, every moderate prefix of a weird N is deficient. An abundant final N therefore has a first fresh prime p for which 2p>s(H)−183.

## At least 53 bases beginning with the escape

Write d=2H−σ(H). At the first escape,

  H≥C,  d≥210,  d/H≤119490/906465,
  p−1>(H−d−185)/2.

The first three inequalities follow from the seed index and the divisibility just proved. Suppose at most 52 distinct fresh bases remain, counting p. Since all their bases are at least p and arbitrary powers have index <p/(p−1),

  I(N)<(2−d/H)(1+2/(H−d−185))^52.

Let x=2/(H−d−185). Here 52x<1, and (1+x)^52≤1/(1−52x). The last expression is <2 provided d(H−d−185)>208H. On the entire allowed range the left side is increasing in d: 2d+185<H follows already from C−2·119490−185>0. Its minimum at d=210 has margin 2H−82950>0. Thus 52 bases cannot make N abundant, and at least 53 distinct fresh bases are required **from the escape onward, including the escape prime**. If “after” excludes that prime, the proven count is at least 52 subsequent bases.

## Stronger special case: the first appended prime escapes

If H=C at the escape, the condition gives p>393396, hence p≥393401; the short prime sieve proves 393401 is the first eligible prime. Even after saturating each distinct base, the first 43532 primes at least 393401 do not bring I(C) to 2. The 43533rd is 977269 and makes this saturation upper bound exceed 2. Exact integer product comparisons, rather than logarithmic estimates, check both endpoints. Therefore at least 43533 fresh bases are required from this first escape onward, including p. The crossing of the upper bound is not a construction of an abundant completion.

Run `python3 seed_escape_independent.py` for the exact seed bitset, inequality checks and rational prime-product comparisons. Its small independent propagation control is H=315 with gaps {2,s−2}: the moderate fresh prime 11 produces 3465, whose only gaps are again {2,s−2} and whose actual excess is 558. The control validates the finite propagation pattern but is not the source of the universal argument.
