# Compulsory squares in the excess-42 construction and a deletion theorem at arbitrary rank

## A modulus chosen from the actual candidate

Let N=7h² have positive excess 42, where h is squarefree and coprime to 105. The defining equation is

    4 ∏_{q|h}(q²+q+1) = 7(h²+3).

All q are 2 modulo 3 by reducing this equation modulo 3. Weirdness requires 41 absent and at least one of 11 and 23 absent, since 1+41 and 1+7+11+23 represent 42. Each constituent of either sum is a distinct proper divisor when the indicated primes are present. Conversely these are the only representations on the allowed small divisors: check 1,7 and the admissible primes 11,17,23,29,41 up to 42. Every composite divisor exceeds 42. Thus exact equality on the restricted branch would settle existence.

For any product W of compulsory square bases put S=σ(W²), M=S/gcd(S,7) and h=Wx. Then M divides W²x²+3. In the cases below gcd(M,W)=1, so x² is fixed modulo M. If its least residue exceeds an independently proved upper bound for x², no candidate exists. This uses the particular divisors forced by abundance. The previous all-moduli control result allows rank and bases to vary with the modulus.

Let f(q)=q²+q+1. The factors f(q)/q² strictly decrease. For a fixed number k of bases we first maximize their product over the permitted primes, and maximize it again with one specified base removed. If the second maximum gives abundancy at most two, the base removed is compulsory. For the upper bound on the largest prime q write c/d for the maximum normalized abundancy (abundancy divided by two) at k−1 bases. If c<d then (d−c)q²<c(q+1). All reported bounds use exact integer comparisons.

| Allowed family | First rank k at which abundance is possible | Compulsory bases | Maximum final prime | Digits in upper bound for x² | Digits in least residue |
|---|---:|---:|---:|---:|---:|
| 23 omitted, 41 omitted | 201 | 147 through 1949 | 4701 | 397 | 825 |
| 11 omitted, 41 omitted | 417 | 383 through 5813 | 6991 | 262 | 2509 |
| At most one base q with 7 dividing f(q), 23 and 41 omitted | 2704 | 2251 | 106069 | 4554 | 19546 |

These three ranks are impossible. Thus a weird candidate in this family needs at least 202 bases in h, at least 418 if 11 is absent, and at least 2705 if h is neither 2 nor −2 modulo 7. For the last assertion, the equation requires the valuations of the f(q) at 7 to sum to 1 when 7 does not divide h²+3. Only q congruent to 2 or 4 modulo 7 can supply this factor. The maximal support with 11 absent is dominated by the one with 23 absent, since replacing 23 by 11 preserves the supplier class. At rank 2704 the maximal support omitting 11 is still deficient by direct multiplication. The number counted is ω(h); add one for ω(N).

For a capped supplier class the maximizing set is obtained by taking the smallest available primes in ascending order while respecting the cap. Its sorted coordinates are at most those of every admissible support of the same cardinality. Upon deleting a maximizing prime, add the smallest omitted prime compatible with the new count. To see why, partition the palette into suppliers and nonsuppliers. The constrained optimum consists of the two initial segments with the number of suppliers equal to the smaller of the cap and the unconstrained optimum's supplier count. Removing one element can change that count by at most one. This yields the single replacement just described, including an earlier supplier previously skipped because the cap was reached.

The director also ran exploratory supplier caps in the accompanying full table. The three rows above received separate independent arithmetic replays. In capped-rank.txt, a true row proves an exclusion at the displayed first possible rank. A false row gives no such exclusion. A missing row means the prime list ended before abundance was attained. The ordinary unconstrained minimum is already covered when the cap exceeds the natural number of suppliers. At rank 202, the general argument for 201 does not carry over: the best 201-base cofactor is abundant. The search for an actual solution continues.

The director derived and implemented the compulsory-product inversion. Team Existence independently reproduced the rank-201 and omitted-11 calculations, following its earlier targeted substitutions. The literature scout identified the 7-adic supplier restriction. The director applied it to the compulsory-product calculation. Independent audit records are included alongside the replays. Dot's review is pending.

## A deletion chosen from all the exact prime powers of N

For odd strictly primitive abundant N, define E=σ(N)−2N, let P=p^a be its smallest exact prime-power block and Q its largest. Write H=N/P, F=σ(P), and s(H)=σ(H)−H. Team Nonexistence obtained s(H)>(p−2)H/p and E<2N/Q. Indeed σ(H)/H>2P/F, and writing Q=q^b gives E=q(σ(N/q)−2N/q)+σ(N/Q)<σ(N/Q)<2N/Q. The first inequality gives the sharper s(H)>(2P/F−1)H. Therefore Q≥2PF/(2P−F) implies E<s(H).

**Bounded exponents.** For any fixed exponent cap A and constant C≥1 only finitely many odd abundant integers have all prime-power blocks in [P,CP]. This is effective for any given integer upper bound for C. A base of exponent j must lie between u=P^(1/j) and v=(CP)^(1/j). Choose a squarefree primorial D with density ρ=φ(D)/D so small that ρ log(C)∑_{j=1}^A 1/j<log 2. Such primorials exist by divergence of the prime reciprocal sum. For P sufficiently large all the bases exceed every prime dividing D. In [u,t] the number of integers coprime to D is at most ρ(t−u)+φ(D), by counting complete periods and one partial period. Partial summation bounds their reciprocal (n−1) sum by ρ log((v−1)/(u−1))+φ(D)/(u−1). Since log(σ(q^j)/q^j)<1/(q−1), summing over j bounds log abundancy by the chosen quantity plus an effective error tending to zero. Small P bounds Q and hence N. In particular, along any sequence of distinct strictly primitive abundant N with bounded exponents tending to infinity, Q/P tends to infinity and E/s(H)<6P/Q tends to zero. This establishes a size relation; obtaining a subset sum at E is a separate requirement.

**Cubefree classification.** If the exponents are at most two, P≥225 implies p≥17 and Q/P<5/2 on the exceptional side of the sharper inequality. For P≥225 every possible base is coprime to 6. Applying the same count for D=6 to the two intervals and using log((v−1)/(u−1))≤log(v/u)+1/(u−1) bounds log abundancy above by

    (1/2) log(5/2)+(7/3)(1/224+1/14) < log 2.

For an elementary check, log(5/2)<1, the rational error is below 1/6 and log 2>2/3. The last inequality follows from the first term in the positive series for 2 atanh(1/3). Thus only P<225 needs enumeration. For each prime power P, enumerate the entries from P through the largest integer strictly below 2PF/(2P−F), allowing at most one power per prime and requiring all single-prime deletions deficient. Monotonicity of abundancy justifies stopping any branch as soon as it becomes abundant. The director's replay found 115 strictly primitive cases. All 115 have explicit proper-divisor omissions using only the divisors of H and their p-multiples. Team Nonexistence independently used a 30-wheel, 181 possible minima below 1024, and a direct finite enumeration. Run balanced.py first and then omissions.py with their supplied receipts. The proof team's four exceptional cases for which *every* deletion total is below E are 3465, 2107575, 2252925 and 172136025. Each is semiperfect.

Hence any strictly primitive cubefree odd weird number would have Q≥2PF/(2P−F) and E<s(H) for the deletion of the smallest full prime power. This includes the least cubefree odd weird number if any exists. In general E<s(H) alone does not imply representation. For N=22365, H=4473 and E=198, all divisors of H small enough to contribute total only 175. The second row supplies the missing terms. Extending the two-row representations to the remaining inputs is open.

The director and Team Nonexistence independently checked the continuous estimates, the 115 integer cases and the four exceptions. The 115 semiperfection certificates can also be verified individually using only distinctness, divisibility and addition. These results leave Erdős 470(i) open.
