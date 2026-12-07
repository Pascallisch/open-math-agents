# A prime-power size bound independent of the other prime sizes

Let A,B be positive integers with κ=B/A>1. Suppose I(N)=σ(N)/N>κ, I(d)<κ for every proper divisor d of N, and gcd(N,B)=1. If p^a is an exact prime power in N and D=τ(N/p^a) counts the divisors of the remaining factor, then

    p^a < [2(B+1)]^(2D).

For every smallest odd weird number, the hypotheses hold with A=1, B=2. Thus p^a<36^D, or a/D<log(36)/log(p), whatever its actual excess, cofactor size, or number of primes. In particular a/D tends to zero uniformly as the marked prime tends to infinity. For the exact 104σ(Q)=105Q+157 construction with every prime at least 317, the bound is p^a<44944^D with D=τ(Q/p^a). No single prime power reaches index 105/104 with this support; consequently for every marked block its complementary M>1 and p[105Q/p−104σ(Q/p)]=104σ(M)−157>0. All proper divisors of Q lie below threshold. The construction remains open.

## Comparing an abundant input with a deficient divisor

Attach events to each block r^b. When b=1 or 2, use one event at price r with weight b, upon which its exact factor I(r^b) enters the product. When b≥3, use two weight-one events. At price r enter its limiting factor r/(r−1); at price r^b replace this by the exact I(r^b). Process all events in increasing order. A block between its two events is called saturated. T is the product of processed prices to their weights, initially 1. The current index X has denominator at most T. Indeed each completed block needs denominator at most r^b and each saturated block at most r−1.

At every stage with events left, X≠κ. If no block is saturated, X is the actual index of a proper divisor. Otherwise the largest saturated prime R divides the numerator in the cross-multiplied equality Aσ(F)∏r=B F∏(r−1), where F is the product of the completed blocks. R divides no factor on the right, since gcd(N,B)=1. In either case |X−κ|≥1/(AT).

Let S be the sum of the reciprocal prices of all remaining events. If S<1, the full index is at most X/(1−S). Each as-yet absent prime costs at most a relative (1−1/r)⁻¹ and restoring the exact powers to the saturated blocks only lowers X. Conversely, retaining every complete block, omitting absent blocks, and using exponent b−1 for each saturated block gives a proper divisor of index at least X(1−S), because its relative factor at each such block is 1−1/r^b. Both estimates use ∏(1−u_i)≥1−∑u_i. If X<κ the full abundant input gives S>1/(BT). If X>κ the deficient divisor gives S>1/(BT+1). The latter lower bound also holds for S≥1. This estimate concerns the whole remaining list, even when arbitrarily many large primes contribute.

## Grouping the remaining events

Set c=B+1 and K=2c. Write t_1,… for the remaining prices in increasing order. There exists j≥1 with t_j<cT·2^j, since otherwise S≤(cT)⁻¹∑2^(−j)<1/(BT+1). Process the first j as one group. Let m be the sum of their weights and R the product of (1+w) over their weights w. The two elementary estimates used below are

    R ≥ m+1,              (c·2^j)^m ≤ K^(R−1).

For the second, expand R−1 in elementary symmetric products. Each product over s weights, all at least one, is at least their average. Summing over s-subsets gives a contribution ≥binom(j,s)m/j. Hence (R−1)/m≥(2^j−1)/j. Finally log_K(c·2^j)≤(j+1)/2 when c≥2, and j(j+1)≤2(2^j−1).

Let U be the product of (1+w) over all processed events. The invariant T≤K^(U−1) initially holds. The new T is at most (c·2^j)^m T^(m+1), hence at most K^((R−1)+(m+1)(U−1))≤K^(UR−1). This proves the invariant after every group. In particular N≤T<K^(τ(N)−1) at the end, because the total multiplier for a block is b+1 for b≤2 and 4≤b+1 for b≥3 (strictness comes from the group price). The separate [convex product comparison](convex-prime-block-crossing.md) gives a sharper whole-number estimate. The point of stopping within a group is to bound one full prime power by the complementary divisor count alone.

For the group containing the event of interest, before the group T≤K^(U−1); throughout this group each price t<c·2^j T≤K^(U2^(j−1)). Indeed log_K(c·2^j)≤(j+1)/2≤2^(j−1) and U≥1. If a≤2, the marked price is p, and D≥U2^(j−1) from the other primes. Raising p to a costs at most an additional factor two in the exponent. If a≥3, use its exit price p^a. If its entry was in an earlier group, U contains its factor two and the other j−1 events in this group supply at least 2^(j−1) to D. If the entry is in this same group, there are j−2 other events here and U consists entirely of complementary credits. Either way U2^(j−1)≤2D. This proves the assertion.

The director developed the grouping argument from the project's fixed-rank event method, a quantitative version of Dickson-type saturation. Terra Nonexistence I and II independently checked the mass estimate, the group inequality and both marked-event cases. Literature priority and external referee review are open. For the classical setting compare Dickson (1913) and Nielsen (2003). A single-event constant independent of rank would be false: primitive squarefree abundant inputs can be constructed with every prime above any prescribed threshold. Grouping is essential to this proof. [Dickson](https://doi.org/10.2307/2370405) · [Nielsen](https://mathdept.byu.edu/~pace/upper_bound_web.pdf)
