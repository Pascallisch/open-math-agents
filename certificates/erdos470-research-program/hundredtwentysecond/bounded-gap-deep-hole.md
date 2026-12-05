# Gap two with arbitrarily deep holes, including strict primitive abundance

There is a concrete negative answer even for actual odd divisor sets, and even when the integer is strictly primitive abundant. Put t=3^a with a≥2, W₀=5t and h=(3t−5)/2. Then

    s(W₀)=4t−3,  σ(W₀)=9t−3,  Δ(P(W₀))=2,  h∉P(W₀).

Here P denotes sums of distinct proper divisors and Δ their maximum successive spacing. The proper divisors, in increasing order, are 1,3,5,9,15,27,45,…,3^a,5·3^(a−1). The greedy formula Δ=max(d−sum of earlier d) gives Δ=2: the initial 3 contributes 2, and every subsequent greedy increment is ≤2. For the hole, h_a≡2 mod3, so any representation must use 5 and omit 1; removing 5 and dividing all remaining coins by 3 would represent h_{a−1}, because (h_a−5)/3=h_{a−1}. The base h₁=2 is absent. Both h and s(W₀)−h grow with a; indeed h/s(W₀)→3/8.

## Making the example strictly primitive abundant

Choose q₁ the least prime >h; Bertrand gives q₁<2h=3t−5. All q_i are the consecutive larger primes. Append them until the first strict abundance crossing and call the result N. Such a crossing occurs by divergence of the prime reciprocal sum. Each q_i>h, and W₀>h, so no new divisor at most h appears when the new factors are adjoined. Hence h remains absent from P(N).

The first extension retains maximum gap 2. Start with the proper W₀ coins and adjoin independent coins q₁ and W₀. Their total span is σ(W₀)+q₁ and their subset-sum gap is still at most 2, because q₁≤s(W₀)+2 and W₀≤s(W₀)+q₁+2. Removing coin 1 from the proper W₀ list raises its maximum subset-sum gap from 2 to at most 3. Add the disjoint row q₁ times that reduced list; its shift gap is at most 3q₁, and 3q₁≤σ(W₀)+q₁+2 since 2q₁≤σ(W₀)+2. These are exactly the proper divisors of W₀q₁, so its Δ is 2.

For each later prime q following q_prev, Bertrand gives q<2q_prev. Since the current prefix W contains W₀q_prev, s(W)≥q_prev s(W₀)>4q_prev, hence 2q<s(W). Now P(W)+qP(W) has gap at most 2 and span (q+1)s(W); adjoining the separate coin W keeps the gap at most 2 because W≤(q+1)s(W)+2. These disjoint rows and W are all proper divisors of Wq. Thus Δ=2 persists through the first crossing.

That crossing is strict in the stronger primitive sense. Its immediately preceding prefix is deficient: W₀ is deficient, and any later prefix has σ divisible by 4 from the distinct singleton factors 5 and q₁, whereas twice an odd integer is 2 mod4, so no intervening prefix can be perfect. Let P be the final prime. Removing any earlier q_i loses an index factor 1+1/q_i≥1+1/P; removing 5 loses 6/5>1+1/P. Removing one 3 loses

    I(3^a)/I(3^(a−1)) = 1 + 2/[3(t−1)] ≥ 1+1/q₁ ≥ 1+1/P,

because q₁≥h+1=3(t−1)/2. Each deletion is therefore no more abundant than the strictly deficient predecessor N/P. All proper divisors are deficient. Since s(N)>N>h and h→∞, both h and s(N)−h are unbounded, disproving any central radius depending only on Δ even under strict primitive abundance. This does not assert h equals the actual excess or that N is weird.

Finite direct controls: a=2 yields N=45·13·17·19=188955, Δ=2 and h=11 missing; a=3 yields N=135·41·43·47·53·59·61=2133740767545, Δ=2 and h=38 missing. Direct divisor and one-prime-deletion arithmetic checked both.

The infinite divisor-closed set {3^i,5·3^i : i≥0} likewise has subset sums with gaps ≤2 and infinitely many missing h_a, so it is not complete. This does not contradict Birch's completeness theorem for the full semigroup {3^i5^j : i,j≥0}, which allows unbounded j. Chen–Fang–Hegyvári, [*On the subset sums of exponential type sequences*, Acta Arith. 173 (2016), Lemma 2.1 and Theorem 1.1](https://doi.org/10.4064/aa8133-3-2016), gives the general greedy bounded-gap criterion and only a positive-density conclusion for two p=3 rays, not completeness. We did not locate a published assertion of the displayed strict-primitive finite counterfamily; this is not an external novelty claim.

Attribution: the literature scout found the fixed-divisor deep-hole and bounded-gap family and its abundant extension. The director independently supplied the first-crossing strict-primitivity comparison and the one-row reserved-coin repair; the scout checked those arguments and supplied the finite controls.
