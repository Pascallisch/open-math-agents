# Why the multiplied high-block budgets do not control high-block mass

Nonexistence I, 7 December 2026. This uses the director's reduced C9–C10 consequence, independently checked in `c10-arbitrary-excess-high-block-audit-terra.md`, and the director's shared-gcd allocation lemma audited in `common-gcd-multiple-deletion-audit-terra.md`. The calculation keeps all pairs on the same actual odd strictly primitive abundant N and E=σN−2N. It is an obstruction to one aggregation method, not an assertion that all pairwise arithmetic is useless.

Suppose t≥3 distinct full blocks m_i=p_i^{a_i} have a_i≥h≥3. Set

    H=∏m_i,  P=∏p_i,
    R_ij=N/(m_i m_j),  g_ij=gcd(σ(R_ij),2R_ij).

The reduced pair bound gives (p_i p_j)^(h−2)<(3B_ij)^3 with B_ij=2R_ij/g_ij. Multiplying over all pairs, and taking the 1/[3(t−1)] power, yields

    H P^((h−2)/3) (∏_{i<j}g_ij)^(1/(t−1))
       < 6^(t/2) N^(t/2).                                       (1)

All g_ij refer to actual complementary unitary divisors of the same N. If one discards them, (1) is automatically implied by H≤N, P≤H^(1/h), t≥3:

    H P^((h−2)/3) ≤ N^[(4h−2)/(3h)] < N^(3/2) ≤ N^(t/2).

Thus the multiplied inequality gives no additional upper bound on the high-block mass H. At actual E=2 each g_ij divides gcd(2N,E)=2, so even inserting its exact value into the left side cannot change this conclusion: its geometric factor is at most 2^(t/2), while the right side has 6^(t/2).

One can retain the shared actual gcd G=gcd(N,E). For t≥4, every ordered recipient/donor pair survives at least binom(t−2,2) of these pair deletions. The allocation lemma gives

    ∏g_ij ≥ G^binom(t−2,2).

Consequently, with λ=(t−2)(t−3)/[2(t−1)],

    H P^((h−2)/3) G^λ < 6^(t/2) N^(t/2).                    (2)

But this weaker common-G form is still automatic whenever G≤H, including every case E≤H. Indeed λ=(t−4)/2+1/(t−1), and

    1+λ+(h−2)/(3h) < t/2  for t≥4, h≥3.

Therefore (2) cannot by itself strengthen the high-mass bound in the small-excess regime. This does not say the stronger inequality (1), with the actual individual g_ij, is automatic for all large excesses: their distribution can contain information lost when replaced by the common G. Nor does it rule out a different combination that uses the actual affine equations, nonuniform cofactors, or divisor-sum representations rather than multiplying these bounds.

The overlap is structural: every high block is removed in t−1 of the pair cofactors, so multiplication repeats the same N on the right binom(t,2) times. Taking the natural root leaves N^(t/2), already larger than the strongest power obtainable from H≤N and P≤H^(1/h). No numerical rank sweep is needed for this obstruction.
