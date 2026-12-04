# Every odd weird number must have at least four prime-power blocks with odd output

For p^e exactly dividing N, call the block contributing if σ(p^e) has an odd prime divisor. Every odd abundant N with at most three contributing blocks is semiperfect. The claim covers all positive excesses and all numbers, with no upper bound on N, its rank or its exponents. Consequently Ω(oddpart σ(N))≥4 for every odd weird N. This is a partial theorem toward the original problem.

A noncontributing block is exactly a singleton Mersenne prime 2^j−1. Indeed a block with e+1 carrying an odd divisor t>1 has an odd geometric factor of length t. If e+1 is a power of two ≥4, it has the odd factor (p²+1)/2>1. The sole remaining case is e=1 with p Mersenne. We call every non-Mersenne input base ordinary here.

It suffices to exclude a primitive abundant weird divisor. Lowering a Mersenne exponent either retains a contributor or removes it; lowering a non-Mersenne prime-power preserves its contributing status until the prime is removed. Thus passing to any divisor never increases the contributing count. A perfect or semiperfect divisor already represents all its multiples. Team Existence proved the at-most-two-contributing-block result by 50 explicit semiperfect divisors; the director independently supplied a positive uniform margin δ>1.9·10^−7 for the index of members avoiding those divisors. Work below uses exactly this previous margin and those actual certificates. Team Existence separately treated excesses 2 and 10 in the three-block case, independently of the all-excess argument.

## At most one ordinary input, with arbitrarily many repeating Mersennes

The proof here even dispenses with the restriction to three contributors. The saturated index of the four Mersenne primes 3,7,31,127, times a tail bound 4095/4093 and 13/12, is 4657471/2357568<2. For any tail containing only Mersenne input primes of lengths j>J, arbitrary exponents cost at most 2^J/(2^J−2), since Σ_{j>J}1/(2^j−1)<2^(1−J), and reciprocating the product of (1−1/q) gives the bound. Thus if an odd integer with at most one ordinary prime is abundant, that base is 5 or 11. Each of these complete exponent families is covered by an exact finite calculation. The order of a possibly enormous new Mersenne prime is never assumed known beyond the stated cutoffs.

| Ordinary base | Last explicit length | Static exponent cells | Cells avoiding all known divisors | Integer semiperfect certificates |
|---|---:|---:|---:|---:|
|5|12|480|319|8|
|11|60|103680|69439|23|

A certificate explicitly sums proper divisors to the positive excess or to N and checks the single-prime deletions. Every other static cell has saturated upper index below 2 even charging the full infinite tail. The independent static maximum gaps below 2 are 20186/22204525 at 5 and 410369461541198731968008277666362/26945083985535642710127547029111726257181981 at 11. [5 certificates](single-ordinary-5.json) · [11 certificates](single-ordinary-11.json) · [Static verifier](verify_single_ordinary.py) · [Receipt](single-ordinary-static.txt)

## Two ordinary inputs and a single repeating Mersenne

Reducing the repeating Mersenne p^e to p leaves at most two contributing blocks. Its additional index factor is <p²/(p²−1), so the prior margin yields δp²<2. Thus p∈{3,7,31,127}. At ordinary bases use q/(q−1), with the all-singleton Mersenne index upper bound 67108864/42303065 from Team Existence. The smaller ordinary base must be 5 except when the repeater is 3, when 5,11,13,17 are possible. For the larger ordinary prime y, its deletion leaves one ordinary base and only the designated Mersenne can repeat. Reusing the proved one-ordinary static cells with all other Mersenne exponents at most one yields y<2/(2−I_max) and the following exact caps.

| Repeating Mersenne | Smaller ordinary base | Larger base at most | Actual prime roots |
|---:|---:|---:|---:|
|3|5|808|133|
|3|11|52|9|
|3|13|30|4|
|3|17|19|1|
|7|5|2199|321|
|31|5|130|25|
|127|5|116|25|

Each of these 518 roots is tested by exact monotonicity in the exponents and a positive rational upper bound for the entire Mersenne tail. The independent static verifier checks every raw proper-divisor witness, then partitions each exponent axis at every certified witness exponent. Within a resulting cell, containment of each witness is constant, and the largest index is the exact product at the upper limits. Its 243,656 resulting Cartesian cells and the 521 distinct numerical witnesses close all seven rows. No Mersenne index cutoff over 30 was required for any of the 518 roots. [Bound checker](three-contributing-caps.py) · [Independent verifier](verify_two_ordinary_one_repeat.py) · [Receipt](two-ordinary-static.txt)

## Three ordinary inputs, all Mersenne bases singletons

Write the bases as p<q<x. If p≥13 the upper over the first three possible ordinary bases 13,17,19 times the all-singleton Mersenne ceiling is <2. Thus p=5 or 11. Bounding the two later factors by (q/(q−1))² gives q<235 or q<16 respectively. For each (p,q), delete x and apply the 50 known numerical certificates. A new static maximum U_pq, explicitly including the infinite binary tail, gives the strict cap x<2/(2−U_pq). There are 42 pairs with a nonempty interval of ordinary x. At all but three pairs x≤5627. The remaining cases are (5,59) with x≤667867, (5,107) with x≤216747 and (5,109) with x≤10078039. [All exact pair bounds](three-ordinary-caps.json) · [Derivation](three_ordinary_caps.py)

For the 7,533 roots x≤10000 and the 18,111 further (5,107,x) roots, the same finite-exponent cells and independent full binary tail bound apply. Each adaptive search stops at positive rational margins or verified explicit semiperfect divisors. The lists contain 15,352 and 19,711 integer witnesses respectively before deduplicating overlapping cases across files. The companion static checker independently reconstructs the pair caps, all primes in the claimed ranges, the source witnesses and the maximum index on the remaining Cartesian cells. [First certificate file](three-ordinary-through-10000.json) · [Second certificate file](three-ordinary-through-216747-pair-107.json) · [Independent verifier](verify_three_ordinary.py) · [Static receipt](three-ordinary-static.txt)

## Symbolic treatment of both largest unbounded-arithmetic ranges

For the remaining two pairs and x>10000 the finite projection uses the actual exponents of 5 and q up through the largest exponent among the 50 earlier certificates and then their saturated limit. The eight possible Mersenne primes of length ≤60 have binary indicator exponents; the remaining entire tail costs ≤2^60/(2^60−2). Charging the largest possible x-factor 10001/10000 leaves 32 cells for q=59, or 38 for q=109. Every one contains 3,7,31. At 59 the exponent u of 5 is 2 or 5, and v_59≥2. At 109 either u=5 or u≥6 and v_109=1. A full prime-power block 5^u with u=2,5 has 31|σ(5^u). In the remaining case σ(109)=110 supplies 5. Thus the positive excess and every deficiency of a prefix after those blocks are divisible by 5 or 31 and also by 2. [Exact finite mask check](check_three_symbolic.py) · [Receipt](three-symbolic-check.txt)

At the actual starter 3255=3·5·7·31 the proper subset sums cover all integers from 18 through s−18, plus 0,1,[3,13],15,16 and their reflections. Hence g=18 and Δ=2. This remains true at 3·7·31·5^u for every u≥1. In fact write c=651, σ=1024, s(c)=373, T=s(5c)=2889. The interval in P(5c) gives every residue modulo 5 in Y(c). If the previous P(5^(u−1)c) contains [18,S−18], nesting supplies [18,T−18]; for T−17≤y≤5(S−17)−1 choose d∈Y(c) congruent to y. Then 18≤(y−d)/5≤S−18. Reflection finishes because 5S−171≥1024. The unchanged low sums and reflection keep the maximum gap at two.

Append the q^v block fully. Since q≤109 and already s≥2889, the full proper-digit interval lifts by the joint prime-power rule 2q≤s−35. The old full divisors also fit, since s(K)/K≥2889/3255 at all subsequent stages, hence K+35≤(q+1)s(K). The least proper subtotal after the q-block in the surviving cells is 55,752,229 for q=59, or 218,224,965 for q=109. In particular 2x≤s−35 throughout both actual x ranges; the same rule appends its complete exponent block. All checked baseline low sums persist.

Finally any remaining singleton Mersennes t=2^j−1 have odd j≥7, and subsequent lengths differ by at least two. At a deficient prefix K, positivity after all remaining factors gives

    δ(K)/(2K) < Σ_{remaining i} 2^(−j_i) ≤ 4/[3(t+1)].

This follows from the product bound for (1−2^−j_i), whose reciprocal is exactly the index of these singleton blocks. The common factor found above implies δ(K)≥10. Thus 2t<8K/15≤s(K)−35. The central interval propagates through every remaining prime regardless of its size. At first abundance, the excess is either ≥18 or is a positive even multiple of 5 below 18, namely 10=3+7. The interval or these two proper divisors give a representation. Any earlier perfect prefix already suffices, and primitive weird candidates have only deficient earlier prefixes. This closes both long ranges symbolically.

The at-most-two-block certificate and the binary product bound belong to Team Existence and its independent director review; the single-ordinary-input proof, seven mixed rows, 42 projected pairs, two symbolic covers and the all-positive-excess three-block synthesis are Team Nonexistence's. No claim regarding existence or nonexistence of all odd weird integers follows from this threshold.
