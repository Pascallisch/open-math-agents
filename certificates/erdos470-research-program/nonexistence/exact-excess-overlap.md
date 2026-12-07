# Recovering a small excess from sparse local divisor-sum tests

Let N be odd and strictly primitive abundant. Write N=∏pᵢᵃⁱ, Dᵢ=σ(pᵢᵃⁱ), S=∏Dᵢ=σ(N), E=S−2N, and D=max Dᵢ. The exact prime-deletion identity gives

    0 < E < S/D.                                                  (1)

Indeed σ(N)=pᵢσ(N/pᵢ)+σ(N/pᵢᵃⁱ), so E=σ(N/pᵢᵃⁱ)−pᵢd(N/pᵢ), where d(X)=2X−σ(X). Choosing a block attaining D proves (1). It is enough that this single deletion be deficient. In particular, for every deficient deletion the actual E is the unique integer in (0,σ(N/pᵢᵃⁱ)) congruent to −2N modulo σ(N/pᵢᵃⁱ). The full-input CRT at small E was given in the earlier general-proof frontier. The bounds below combine lower-order output checks with selected input congruences. [Earlier deletion bounds](deletion-depth.md) · [Full input CRT](general-proof-frontier.md)

## How many local tests suffice

Fix 1≤t≤ω(N) and a candidate excess e>0. For each odd prime ℓ dividing S, arrange the valuations vℓ(Dᵢ) in decreasing order. Let uℓ be the sum of the first t entries and wℓ the sum of the remaining entries. Set

    Kₜ=∏ ℓ^uℓ,       Oₜ=∏ ℓ^wℓ,       v=v₂(S),       Mₜ=2^(v+1)Kₜ=2S/Oₜ.

Take a divisor Q=∏pᵢᵇⁱ of N with gcd(Q,e)=1. The following checks use only block products, a dyadic valuation and the indicated deleted cofactors.

1. Each product of t distinct Dᵢ divides 2N+e.
2. v₂(2N+e)=v₂(S). The right hand side is the sum of the individual dyadic valuations.
3. At each pᵢ∣Q, σ(N/pᵢᵃⁱ)≡(1−pᵢ)e modulo pᵢᵇⁱ.

These conditions are equivalent to

    E ≡ e  (mod Q Mₜ).                                           (2)

For the odd output part, the highest valuation of a t-block product at ℓ is precisely uℓ. Every product of fewer blocks divides some t-block product. For the dyadic part, equal valuations v mean that S and 2N+e agree modulo 2^(v+1). For input p, the identity (1−p)Dᵢ=1−p^(aᵢ+1) gives σ(N/pᵃ)≡(1−p)σ(N) modulo each pᵇ∣pᵃ. Since p divides N, the test is precisely E≡e modulo pᵇ. Each tested p is then coprime to S because p is coprime to e. Thus Q and Mₜ are coprime whenever the checks pass. Conversely divisibility by Q Mₜ immediately gives all the separate checks even before using coprimality.

Consequently the possible E form a progression of spacing Q Mₜ inside (0,S/D), containing at most

    ⌈Oₜ/(2QD)⌉ integers.                                         (3)

In particular, **if Oₜ≤2QD and e lies in (0,S/D), passing the checks proves E=e**. Another sufficient formulation requires Oₜ≤2QD and 0<e<Q Mₜ. Both E and e then lie in the same period starting at zero. When 1<e<P⁻(N), the second target condition holds automatically because Mₜ≥2D. Such a verified e is missing from the proper divisor sums of odd N, and N is weird. For larger specified e, the additive decision is the actual subset-sum test on the divisors at most e. This criterion imposes no rank or exponent bound.

At t=1 with no input tests, O₁ counts the repeated odd prime powers across the individual successor factors. A false small target requires O₁>2D. At greater t only valuations beyond the t largest at each output prime matter. If the threshold has not yet been reached, it suffices to verify input congruences whose moduli have product at least Oₜ/(2D), with gcd(Q,e)=1. The blocks with the largest input powers can be tested first. The separate input-only argument can even omit one entire block without any output-factor tests. For N=Bpᵃ, (1) gives E<σ(B)<2B. If E≡e modulo B, e has the parity of E and 0<e<2B, then E=e. The parity of E is determined by whether the odd N is square.

More generally, (1) implies E<2N/(D−1). Thus if R∣N and R≤D−1 one can omit an arbitrary combination of input powers of product R. The remaining input modulus N/R and parity force equality whenever 0<e<2N/R. In the range 1<e<P⁻(N) the target meets this bound whenever N/R contains at least one input prime.

## An explicit sparse choice of products

For each odd ℓ dividing S select t indices attaining uℓ. Check the odd parts of just these products, together with the single dyadic check. This establishes every t-block divisibility. Duplicated products may be discarded, as may any whose odd-part valuation is covered at each prime by other selected products. Thus at most ω(oddpart S) output products suffice irrespective of the number of t-subsets. A smaller family is a set cover of the output primes, with an index set J covering ℓ when Σ_{i∈J}vℓ(Dᵢ)=uℓ. The replay exhibits an exact two-product cover for all 595 pairs in the control below.

Giant successor values need no factorization. Let dⱼ be the odd part of Dⱼ and let L(j,s) be the lcm of the odd products of at most s among the first j indices. Distinguishing whether the last index occurs gives

    L(j,s)=lcm(L(j−1,s), dⱼL(j−1,s−1)),     L(j,0)=L(0,s)=1.

The terminal L(r,t)=Kₜ can be computed in O(rt) gcd/lcm operations with t+1 stored integers. The single test Kₜ∣2N+e and the dyadic valuation then capture every required product. Also Oₜ is exactly the gcd of every complementary (r−t)-fold product of the dᵢ. If at most t entire prime powers lie outside any unitary core B, this implies Oₜ∣oddpart σ(B). Hence a passing wrong target in the small range of (3) requires

    2QD < oddpart σ(B).

This confines every remaining prime power in a false positive to an effective range for that B, with no initial bound on any of their bases or exponents. If 2QD reaches that core bound, passing the tests proves equality.

## A genuine wrong target of the form 2s²

Use the previously published odd, squarefree, strictly primitive semiperfect Lucas–Carmichael N with 35 prime factors, coprime to σ(N). Its actual E is represented by 28 distinct proper divisors. The earlier witness had p+1∣N+1 at every prime but failed the dyadic valuation required at e=2. [Original integer and 28-divisor certificate](check_lucas_control.py) · [Earlier scope](deletion-redundancy.md)

The new target is e=2s² for the odd integer

    s = 585322939211731382124138684386832562369.

It is coprime to N. For every one of the 595 unordered pairs p,q∣N, (p+1)(q+1) divides 2N+e. Both 2N+e and σ(N) have dyadic valuation 106. The input-deletion test modulo 7 also holds. Nevertheless ⌊E/e⌋=997, so the wrong target is strictly inside the genuine deletion range. The odd output primes are 3,13,19,29 and their top-two aggregate valuations are respectively 6,2,2,2. It suffices to check just the two input pairs (2963,5927) and (20357,29753) as well as the dyadic valuation. No single pair captures all four maxima.

For the singleton tests s=328108954439565976684429675155670847 passes every output block, the exact valuation 106, and the input-deletion tests at both 7 and 17. The actual excess exceeds this 2s² by a factor greater than 3.17 billion. Alternatively s=601013492410754728970785973770699684033 passes every output block and the five input tests at 7,23,47,71,151, with ⌊E/(2s²)⌋=946. These constructions use the Lucas–Carmichael congruences to obtain square roots of −N at each odd output prime, then lift the roots to the required powers and solve the separate dyadic congruence. The actual divisor sum rules out all three large false targets. The case of a preassigned bounded target such as 2 remains open. [Growing-rank controls with unrestricted target class](unbounded-overlap-controls.md)

The special shape gives a stronger size test than counting all integer phases. For e=2s² one must have v≥1. The output, dyadic and input congruences become

    s²≡−N modulo Kₜ,    s²≡2^(v−1)−N modulo 2ᵛ,
    s²≡σ(N)/2 modulo Q,

where the last fraction uses the inverse of 2 modulo the odd Q. Compute all roots and compare their least representatives with s≤⌊√((S/D−1)/2)⌋. In the 35-prime control this bound is 57956627037176307450383695044922485901462. Already with Q=1 and t=2, the modulus exceeds the bound. Exactly one of the 64 root classes has a coprime positive representative in range, the wrong pair target above. At t=3 even the least unrestricted positive representative, 864215864097266194755489729180010595932686143, exceeds the entire range. Thus the triple checks reject every possible twice-square excess on this input while O₃ still exceeds 2D. The replay lifts every root by one prime-power digit at a time and combines the full lists by CRT.

At the smaller positive control N=32445 the individual output products give O₁=13 and D=104. With e=6 all checks pass, certifying the actual exact excess. The rank-nine primitive control N=33426748355 has (O₁,O₂,D)=(405,27,32), so the uniform sufficient threshold already holds at pairs. At the singleton level, one input test modulo 11 gives 2QD=704>405 and gcd(11,E)=1, also certifying the same excess. [Arithmetic, sparse certificates and true controls](check-exact-excess-overlap.py) · [Output](exact-excess-overlap.txt)
