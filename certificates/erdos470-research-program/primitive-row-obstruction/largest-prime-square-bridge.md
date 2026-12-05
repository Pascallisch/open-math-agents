# Audit: excess at least the square of the largest prime

No theorem or counterexample settling the proposed implication was found in the checked project records or a targeted primary-source search:

> If N is odd and strictly primitive abundant, P is its largest prime factor, and E=σ(N)−2N≥P², then N is semiperfect.

This is an unresolved proposed bridge, not a proof of nonexistence of odd weird numbers or a claim that the literature has been exhausted. The condition E≥P² alone does not imply P²|N, so the phrase “higher P row can contribute” additionally requires that P occur to exponent ≥2.

## Actual strictly primitive controls

N=12705=3·5·7·11² has σ(N)=25536, E=126≥11²=121. Its deletions by 3,5,7,11 have excesses −2086,−826,−438,−6, respectively, and are all deficient; monotonicity of the abundancy index under divisibility makes N strictly primitive abundant. Its excess is represented by 121+5, two distinct proper divisors, so it is semiperfect, with a genuinely used P² row. It confirms the regime exists, but supports rather than falsifies the conjecture.

N=1575=3²·5²·7 has σ(N)=3224 and E=74>7²=49; its prime deletions have excesses −58,−6,−47. It is semiperfect, e.g. 74=1+5+7+15+21+25. Its largest prime occurs only once, so there is no P² row despite E>P².

Amato, Hasler, Melfi and Parton, [*Primitive abundant and weird numbers with many prime factors*, §5, Question 5.3](https://libra.unine.ch/server/api/core/bitstreams/c4167ac7-f54c-4504-84b9-6b489126b788/content#page=22), asked whether any primitive weird number has its largest prime to exponent ≥2. That is a broader different condition, includes even numbers, and is posed as open in their paper. Their question does not assert the present E≥P² implication, and the 1575 control shows why the two formulations are not equivalent.

## Fixed core and a free prime

The project’s `../nonexistence/saturated-support.md` gives an exact finite carry graph for coprime H,p. Put S=σ(H), let Y(H) be all distinct-divisor subset sums and Y*(H) those of proper divisors. A semiperfect Hp^k corresponds to a length-k path from carry 0, with transitions c→(c+x)/p, x∈Y(H), terminating at H−z for some z∈Y*(H). Its reachable carries lie between 0 and C=ceil(S/(p−1))−1; hence if *any* height works, one works by k≤C, and every later height works. This is an effective decision and first-success bound, not a theorem that an accepting state exists.

There is an actual all-height obstruction: H=70 and p=1009 yield weird H p^k for every k≥0. Indeed σ(70)=144<1009. In a hypothetical subset representation of 70p^k, all selected terms below the top p^k row have total <p^k, while every top coefficient is a subset sum of divisors of 70. Its coefficient must therefore equal 70, requiring a semiperfect representation of 70. At top exponent k the coin 70p^k is forbidden, and 70 is weird. These examples are even, and for k>0 are not strictly primitive abundant; they disprove an arbitrary-core eventual claim, not the odd primitive bridge.

A genuine positive theorem is the project’s `../nonexistence/least-prime-axis.md`: if Hp^a is abundant and p is its least prime factor, some Hp^b with b≥a is semiperfect, with b≤max(a,floor((σ(H)−1)/(p−1))). This does not imply semiperfection at the original a, and it is the *least*-prime axis, not the largest P in the proposed bridge. The same record cites [Bergelson–Simmons, Theorem 1.11](https://people.math.osu.edu/bergelson.1/BS_CompleteSets.pdf#page=4), and [Graham, §3 Theorem 1](https://fanchung.ucsd.edu/ron/papers/64_01_unit_fractions.pdf#page=4), as primary inputs to its existence argument. [Friedman 1993](https://doi.org/10.1006/jnth.1993.1057) treats divisor-sum reciprocal and fixed-support power questions. These works motivate the carry construction; no source found states this exact graph bound as new or as a prior theorem, so no priority claim is warranted.
