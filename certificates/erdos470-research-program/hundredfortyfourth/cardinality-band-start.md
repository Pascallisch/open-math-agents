# Fixed-cardinality prime bands start an interval beyond the greedy width

Let C≥3 be odd, and suppose its divisor subset sums (full or proper, as available) contain `[F,U]` of width `W=U−F+1`. Let `q₁<…<q_m` be distinct fresh prime bases, with `q_(i+1)−q_i≤W`. All coins used below are actual old divisors and distinct bare primes. Therefore the representations are proper-divisor representations in any odd completion with this unitary old core and at least these prime blocks, at arbitrary exponents. The primes can each be much larger than W.

Write `L_k` for the sum of the k smallest q, `H_k` for the sum of the k largest q, with empty sums zero, and `P=Σq_i`. Using exactly k bare primes and old coins covers all of

    [F+L_k, U+H_k].

One monotone path from the first k indices to the last k indices is enough: increase a permissible selected index by one, maintaining strict index order, until the last tuple is reached. Each step increases the shifted interval by a single adjacent prime gap, at most W, hence the translated integer intervals meet or touch. No subtraction or repeated coin is used. The endpoint statement is valid for k=0 and m, with a zero-step path.

For the resulting certified intervals of successive cardinalities, k and k+1 touch exactly when

    D(k):=L_(k+1)−H_k ≤ W.

The statement is about the guaranteed intervals, not about other representations that might bridge them. We have `D(m−1−k)=D(k)`, and `D(k+1)−D(k)=q_(k+2)−q_(m−k)` is nonpositive toward the midpoint. Consequently one inequality `D(k₀)≤W` with `0≤k₀≤floor((m−1)/2)` joins **all** cardinalities k₀ through m−k₀. This gives the long central band

    [ F+L_k₀, U+P−L_k₀ ].

This is an extension of the earlier small-choice cardinality overlap, not a claim that the idea of fixed-cardinality shifts is new. The exact leading k, bilateral endpoints, and arbitrary m are the useful parts. Any actual excess in the band proves semiperfection. Out-of-band targets are not excluded.

## A quantitative trigger from an actual prime shell

Odd prime spacing gives `H_k−L_k≥2k(m−k)`, term by term. If the connected cluster has upper endpoint at most R, then `D(k)≤R−2k(m−k)`. In particular for `W<R` the sufficient choice `k=max(1,ceil((R−W)/m))`, whenever `k≤floor((m−1)/2)`, yields `D(k)≤W` and startup anchor `L_k≤kR`. This is an explicit width-to-anchor tradeoff. If the actual ordered distances or exact D cross earlier, use that smaller k instead.

Without assuming an initially connected cluster, take T actual fresh prime bases in `[X,R]`. Break their ordered list at gaps larger than W. There are at most `1+floor((R−X)/(W+1))` runs. Thus at least one run has at least `ceil(T/(1+floor((R−X)/(W+1))))` bases; the preceding size inequality can be tested on that run. This does not prove that abundance alone supplies the required local count. It is a concrete sufficient condition converting a shell with enough actual inputs into a long represented interval, even after a failed greedy bare-coin start.

At any later tail break we may regard the entire old core plus all cluster prime powers as the captured prefix, and apply the [late-tail test](../hundredfortythird/late-tail-interval.md) to this new interval. The cluster band retains a positive anchor, so neither this construction nor that test resolves exact excesses below the left endpoint.

## Actual remote-prime control

The integer replay uses `C=315`, old proper interval `[3,306]`, and the first 200 primes above 10000. It finds the first exact merging cardinality by integer prefix sums, then explicitly represents a chosen target inside the band with distinct old divisors and exactly one allowed cardinality of fresh coins. The entire group lies far above the old width 304. This is an additive interval certificate, not a claim about the actual excess or weirdness of a completed integer.
