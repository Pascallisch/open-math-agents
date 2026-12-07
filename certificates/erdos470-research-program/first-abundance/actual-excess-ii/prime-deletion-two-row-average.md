# Physical two-row deletion averaging: exact scope

Terra, 2026-12-07. This addresses the director's proposed average over prime deletions and uses the director's previously recorded strictly primitive three-row control from `nonexistence/primitive-three-row-obstruction.md`. It does not assume a complete normalized core or matched row digits.

Let N be a positive abundant integer with actual excess E=σ(N)−2N. For p^a||N, let h=N/p^a. Call p favorable if E is a sum of distinct proper divisors of N from its two physical p-layers {d,pd:d|h}. Each row's core subset is independent, as in `t17-unmatched-row-audit.md`. A favorable deletion implies N is semiperfect by complementing that actual E subset in the proper-divisor total N+E.

For any fixed actual E witness T, put

    U(T)={p|N : p² divides at least one coin d in T}.

Every p outside U(T) is favorable using the very same T, because all its coins have p-adic exponent 0 or 1. Thus the exact number of favorable p supplied by T is at least ω(N)−|U(T)|. In particular any semiperfect N with a singleton prime factor p||N has a favorable p; for such p the two rows contain every proper divisor of N, so favorable p is actually equivalent to semiperfection. Consequently a theorem asserting a favorable deletion for every strictly primitive odd abundant N would, already on squarefree inputs, exclude odd weird numbers in that entire subfamily. In the singleton subcase a deletion average cannot dispense with the initial actual-E representability question.

There is a quantitative conditional average. For each positive integer d,

    Σ_{p²|d} p² ≤ d.

For one prime this is immediate; for two or more it follows because the product of integers ≥4 dominates their sum, and that product divides d. Summing over T yields

    Σ_{p∈U(T)}p² ≤ Σ_{d∈T} Σ_{p²|d}p² ≤ E.

Hence, with F the set of all favorable prime factors,

    Σ_{p∈F}p² ≥ Σ_{p|N}p² − E.                                (1)

This is a conditional theorem: it requires an actual proper-divisor subset T summing to E. If Σ_{p|N}p²>E, semiperfection is equivalent to the existence of a favorable prime. More generally if p₁<⋯<p_r are the input primes, and k is the largest index for which p₁²+⋯+p_k²≤E, then at least r−k prime deletions are favorable. This can be strictly stronger than the single-large-prime observation p²>E, but does not create an E witness from abundance.

The restriction to odd N cannot be dropped: N=70 is strictly primitive abundant with E=4, since its maximal proper divisors 35,14,10 have deficiencies 22,4,2. Its proper divisors 1,2,5,7,10,14,35 do not sum to 4, so no prime deletion is favorable. This is the familiar even weird control, not an odd counterexample.

Even for odd strictly primitive inputs, one cannot assert that every deletion is favorable. The director's N=23082885=3²·5·7·127·577 has true E=246; the two p=3 rows miss it, while the third p-layer gives the physical witness 246=127+105+9+5. Since 5||N, its two 5-layers contain that witness, so the p=5 deletion is favorable. Thus this control defeats a fixed-row claim but does not defeat an existential average. The nonrigid central-gap case N=342225 and the other explicit favorable witnesses remain documented in `prime-power-packet-central-gap.md` and `central-gap-residue-intersection.md`.

The genuinely open issue is whether strict primitive odd abundance forces an E witness with U(T)≠{p:p|N}, or forces some two-row witness directly. Neither (1) nor independence of the unequal row digits proves this. No odd weird integer or odd counterexample to the existential statement is claimed here.
