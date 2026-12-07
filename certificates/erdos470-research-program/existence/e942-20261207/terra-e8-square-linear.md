# Two linear square-prefix candidates at actual excess eight

Team Existence, 7 December 2026. These are exact variable-prefix constructions, not discovered odd weird numbers. The prior E=8 dominant *prime-square* construction and its Lean proof are the director's [`e8-dominant.md`](../../actual-excess-directive/angular/order/e8-dominant.md), with both Nonexistence leads' checks credited there. The present H=z² may have arbitrarily many prime factors and need not be a dominant prime-power block. The general square-terminal inverse is a standard divisor-sum identity. No claim is made that these formulas are new in the literature, and no Posca P25 E=4 scan was run.

Choose ε∈{−1,1}, and let z be an odd positive integer with

    t=2z−4ε−1 > 7 prime,  gcd(t,z)=1,  gcd(21,zt)=1.   (1)

If the **literal** divisor-sum equality

    σ(z²)=2z²−z−2ε                                        (2)

also holds, then N=z²t is odd weird. Multiplicativity applies because gcd(t,z)=1; substitution gives σ(N)−2N=8 exactly. All divisors of N at most 8 are odd; the only possible sums of distinct such divisors equal to 8 are 1+7 and 3+5. Both are unavailable since 3,7∤N. Hence the actual excess is not representable, and complementation gives weirdness.

The explicit freshness condition is essential: ε=1,z=5 gives t=5, so primality and gcd(21,zt)=1 alone would not justify multiplicativity. For (1), freshness also follows automatically once t>7 and gcd(21,zt)=1, since gcd(z,t) divides 5 for ε=1 and 3 for ε=−1; it is nevertheless retained as an explicit check.

The two equations come from selecting the two natural ordered factorizations of z²−4. The exact E=8 singleton inverse for an actual square H=z² is

    D=2H−σ(H)>0,  D | H−4,  t=2(H−4)/D−1.

For ε=1 take D=z+2 and (t+1)/2=z−2, giving t=2z−5 and σ(z²)=2z²−z−2. For ε=−1 take D=z−2 and (t+1)/2=z+2, giving t=2z+3 and σ(z²)=2z²−z+2. Since z is odd, gcd(z−2,z+2)=1. More general factorizations D·(t+1)/2=(z−2)(z+2) remain outside these two specializations.

## Rank restriction and literal controls

Any z satisfying (1)–(2) has at least **11 distinct prime bases**. The 3- and 7-free support has smallest possible primes

    5,11,13,17,19,23,29,31,37,41,....

For each 1≤k≤10 separately, put z_k equal to the product of the first k such primes and U_k the product of their saturated factors p/(p−1). If ω(z)=k then z≥z_k and

    σ(z²)/z² < U_k < 2−1/z_k−2/z_k²
                       ≤ 2−1/z−2/z²
                       ≤ 2−1/z−2ε/z²,

contradicting (2). The [replay](terra-e8-square-linear.py) checks all ten inequalities as exact fractions using each rank's own z_k; [output](terra-e8-square-linear.out). It imposes no bounds on prime heights. The first branch further has z≡2 mod3, because z and t=2z−5 must both be prime to 3. Terra Nonexistence II observed that 5∤z as well: otherwise the prime t=2z−5 is divisible by 5, and t>7 excludes that possibility. The director checked the resulting exact saturation comparisons through the first 26 eligible primes 11,...,113, and the replay independently checks each k=1,...,26 against its own minimum product. Hence **ω(z)≥27 when ε=1**. This strengthening does not apply to ε=−1, whose separately verified bound remains 11.

The replay checks six literal 3,7-free inputs with fresh prime terminals: (ε,z,t)=(1,11,17),(1,17,29),(1,23,41),(−1,5,13),(−1,17,37),(−1,29,61). Their true excesses are respectively −1720,−7552,−20152,−216,−9720,−48600, so none satisfies (2). These are controls, not a search or evidence against higher rank. The open constructive task is an actual z satisfying both (1) and (2), followed by independent verification.
