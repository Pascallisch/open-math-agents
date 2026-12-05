# From a fixed-cardinality start to every proper divisor layer of a comparable prime shell

A structural extension of the [cardinality-band theorem](cardinality-band-start.md). It does not assume a bound on the actual prime exponents or an ex ante fixed number of primes in the shell.

Let C≥3 be odd with `S=σ(C)`, `s=S−C` and an actual proper-divisor-sum interval `[F,s−F]`. Let the whole fresh cofactor `B=∏q_i^{a_i}` have m≥2 distinct bases in `[Q,R]` with `R≤2Q`, and all `a_i≥1`. Put `v_1=q_min`, `P=Σq_i`. Suppose the consecutive base gaps fit the old interval width, and k₀ merges the cardinality intervals as in the preceding theorem. The initial interval is `[A,s+P−A]`, where `A=F+L_k₀`, of length W₀.

Write `d₂=P⁻(C)`, `P_C=P⁺(C)`, and define the proper old row's greedy deficit

    Δ = max_{d|C,d<C} (d − Σ_{e|C,e<d} e).

Suppose

    W₀ ≥ max(C,d₂q_min),
    β := 1+(m−1)Q/R ≥ P_C,
    (S−1)β ≥ R·max(1,Δ).

Then the actual proper divisors of `N=CB` represent **every** integer in `[A,σ(N)−N−A]`. In particular any actual positive excess `E≥A` with `N≥A` proves semiperfection. The theorem leaves E below the positive anchor open.

## Why the rows actually fit

Reserve all bare q_i, as the cardinality interval uses them as a common coin set. The initial old interval used only the proper old divisors. First add the old full coin C, whose size is at most W₀. Then add all `d₂q_i` in increasing order, starting at `d₂q_min≤W₀`; every next coin is at most twice the preceding one, and after fitting a coin the width is at least twice its value. For each higher old divisor d, add the whole list `d q_i`. Consecutive old divisors have ratio at most P_C: any old divisor below C can be multiplied by an as-yet unsaturated prime of C. Since `Σq_i≥β q_max`, after completing one such row its mass alone covers the next row's largest scale. This completes degree one, with width at least `(S−1)β V₁`, where V₁=q_max. No bare q_i has been added a second time.

For an internal degree j (1≤j<Ω(B)), let V_j be the largest divisor of B having j prime occurrences. At the exponent vector realizing V_j, let A₁ be the occupied bases, and A₂ the bases under their exponent cap. They are nonempty and their union is the whole support. By moving one occurrence from an occupied base to a different underfull base, one gets `|A₁||A₂|−|A₁∩A₂|≥m−1` distinct other degree-j divisors. Each is at least `(Q/R)V_j` and none is larger than V_j by maximality. Thus the sum of the distinct bare degree-j scales is at least βV_j. This count does not treat duplicate occurrences of a prime as different divisor coins. Also the degree-j scales, sorted by value, have consecutive ratios at most 2: one can move between exponent allocations by such single exchanges, each with ratio in `[Q/R,R/Q]`, so a larger factor gap would disconnect the graph.

For each degree j≥2 below the top, the smallest scale is at most `R V_(j−1)` (remove one prime factor from the smallest new scale). The completed previous mass is enough to add the smallest new bare scale. Add all bare scales in order using the adjacent ratio≤2. Their accumulated mass alone, ≥βV_j, then allows every coin `d₂v` in this degree. All later old divisor levels follow by the ratio bound P_C as in degree one. This gives full row mass at least `SβV_j` for the next step.

At the top, the unique scale is B and the width from below is at least `Δ B`, because `B≤R V_(Ω(B)−1)`. Add the proper old divisors at scale B in increasing order, using exactly the definition of Δ. Do not add N itself. Every coin added is distinct, since old and fresh prime supports are disjoint and the degree and old-divisor labels uniquely identify the divisor. Initially the right endpoint was `s+P−A` with all those old-and-bare coins reserved. After adding the other proper divisors, the right endpoint is `σ(N)−N−A`, as asserted. The elementary interval extension rule used throughout is that an integer point coin at most the current integer width can be added without a gap.

## Abundance forces the initial band on an actual core

Take `C=585=3²·5·13`, `S=1092`, `s=507`, exact proper interval `[36,471]`, W=436, Δ=2. Require all fresh prime bases in `[437,873]`, with arbitrary positive exponents. If the result is abundant it has at least 30 fresh bases, since even saturating 29 at the least allowed numerical base gives `1092·437²⁹≤1170·436²⁹`. The whole shell spans W, so the gap hypothesis holds automatically. With k₀=14 and m≥30, `D(14)≤873−2·14·16=425≤436`. The initial band width is at least `436+448+2q_min≥3q_min` (since q_min≤873), and in particular exceeds C. Here `β≥15.5>P_C=13`, and `(S−1)β>2R`. All the inequalities of the full fold therefore hold, at every exponent. This already gives the coarse result

    every such abundant N with actual E ≥ 12258 is semiperfect,

since `A=36+L₁₄≤36+14·873=12258` and N>A. The shell assumption does allow actual abundance: the first 38 primes in the shell, through 673, already yield an exact abundant singleton completion. Their actual E is above the threshold, so this is a rigorously semiperfect control, not a witness. The coarse computation alone leaves smaller actual excess; the next paragraph closes it for this same shell. No conclusion is made about arbitrary remote tails outside the fixed comparison range. The observations combine real cardinality startup, reachable row mass and exact complement; they do not assume that a generic high-mass support presents such a shell.

## Complete closure of the 585 shell, including all actual excesses

There are exactly 66 primes in `[437,873]`. Saturating the **37 smallest available primes** still gives index below 2, confirmed by exact integer products. By monotonicity in the primes and saturation in their exponents, every abundant completion therefore contains at least 38 bases.

For any actual support of at least 38, the worst value of `D(1)=q₁+q₂−q_max` is bounded by the worst consecutive block of 38 primes from the full ordered pool. Indeed fix the second prime q₂ of the chosen support. Increasing the first to its immediate predecessor in the pool and lowering the remaining 36 to the first 36 following q₂ only increases D(1), yielding a consecutive block. A larger support can first be reduced to its 38 smallest for this upper estimate. The exact 29-block maximization gives **373**, less than W=436, at the block from 617 to 863. Thus we may choose k₀=1 for all actual abundant completions. Moreover the least base in any support of at least 38 is at most 617, so `A=36+q_min≤653` and `W₀≥436+(m−2)q_min` already exceeds both C and `3q_min`; the other row hypotheses hold as above.

The exact equation `1092 σ(B)−1170B=E` gives `78|E`. Below 653 its positive possibilities are 78,156,234,312,390,468,546,624. The first six lie in the old proper interval `[36,471]`. The last is the sum of two distinct old available coins `585+39`, both proper divisors of CB. The only missing case E=546 is **impossible**, since the exact equality would become `14σ(B)−15B=7`, forcing `7|B` modulo 7, contrary to the shell. All E≥653 are covered by the full fold. This proves: every abundant unitary completion of 585 by any number of distinct fresh primes from `[437,873]`, at arbitrary positive exponents, is semiperfect. It is an infinite but restricted family. No global bound, candidate equality or solution of 470(i) follows.

The arithmetic lemma for consecutive supports generalizes: for a full ordered pool, a fixed size m and `k≤floor((m−1)/2)`, fix the (k+1)-st chosen base. Taking its k immediate predecessors and the m−k−1 immediate successors maximizes `L_(k+1)−H_k` among supports with that fixed position. This reduces worst-case cardinality startup from all subsets to consecutive blocks.
