# Zero-sum exterior bundles and an odd reservoir

Let N be odd, d>1 a proper divisor, and g|gcd(d,E), where the actual excess E is even and at least d. Put m=d/g and t=(E−d)/g, necessarily an odd nonnegative integer. Suppose proper-divisor subset sums of m contain every odd integer in [L,U], with L,U odd. Select pairwise disjoint pairs (w_i,w_i′) of proper divisors of N, none dividing d, such that g|(w_i+w_i′). Put b_i=(w_i+w_i′)/g. Each b_i is a positive even integer. If the pairs can be ordered so that

    b_i/2 ≤ (U−L)/2 + 1 + Σ_{j<i} b_j/2,                     (1)

then every odd t in [L,U+Σb_i] is representable. Indeed divide the odd positions by two; the original progression has (U−L)/2+1 consecutive integer positions, and adding pair i shifts it by b_i/2. Inequality (1) makes the translates meet or touch. The chosen scaled proper-m divisors are proper divisors of d, the exterior coins do not divide d, the bundles are disjoint, and the coin d is separate. Thus any actual E=d+gt in the resulting odd interval is a proper-divisor subset sum. This needs only a partial odd interval, not a full center.

A systematic source of disjoint pairs is available if N is divisible by d q1 q2, where q1,q2 are distinct primes coprime to d and g|(q1+q2). For each u|d use the pair (q1u,q2u). These coins are distinct, proper divisors of N and outside d. Let c=(q1+q2)/g, an even integer, and let Δ_full(d) be the maximum gap in the full-divisor subset sums of d. If

    c·Δ_full(d) ≤ 2((U−L)/2+1),

then all these pair shifts join, covering every odd t∈[L,U+cσ(d)]. This is an exact sufficient condition, not an assertion that the complementary fresh primes or the width inequality always exist.

Actual strictly primitive control: N=15015=3·5·7·11·13 has excess E=2226, and N/13=1155 is deficient, as are all other immediate deletions. Choose d=1155, g=7, m=165 and t=153. The proper subset sums of 165 cover all odds in [45,75], but do not contain t=153. The two exterior pairs (39,143), (91,273) have normalized sums 26 and 52; the conditions are 13≤16 and 26≤29. Thus 153=75+26+52, with 75=1+3+5+11+55, yielding the explicit distinct-divisor representation

    2226=1155+39+143+91+273+7(1+3+5+11+55).

Here g|gcd(d,E) but g is not gcd(d,σ(d)); the result only needs actual divisibility of E. The control is semiperfect and does not establish that any odd weird N has such pairs.
