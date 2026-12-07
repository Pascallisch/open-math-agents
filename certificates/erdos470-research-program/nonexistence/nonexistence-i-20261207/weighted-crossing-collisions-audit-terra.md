# Weighted crossing and literal subset collisions

Nonexistence I independent audit, 7 December 2026. The director supplied the weighted first-crossing inequality and its connection to Pascal Wallisch's first-abundance question. The exact count below independently checks the integer endpoint. It does not prove the required target overlap; the formal question is in `hundredninetysixth/incoming/dot/pascal-2026-12-06-first-abundance-pigeonhole.md`.

## Weighted block lemma

In the setting of `convex-block-crossing-audit-terra.md`, take positive integers β>α, positive integer block heights b_i and integer bases n_i≥2. Sort by nondecreasing actual slopes s_i=f'_{b_i}(u_i)<0, where u_i=log S_{b_i}(n_i), and stop at the first crossing I=∏I_formal(n_i^{b_i})≥β/α. Put D=∏(b_i+1) and λ=−1/s_last. Then

    α∏S_{b_i}(n_i) · [I/(β/α)]^λ < (α+1)^D.                    (1)

For proof use the same reference bases z_i=(α+1)^{D_(i−1)} as in the cited audit, so I_ref<β/α and α∏S_ref+1=(α+1)^D. If a proper prefix h is cheap, α'=α∏_{i≤h}S_i obeys α'+1≤(α+1)^{D_h}; its first-crossing property gives β'=β∏_{i≤h}n_i^{b_i}>α'. Induct on the suffix. Its last slope equals the original last slope and its crossing ratio I_suffix/(β'/α') is exactly I/(β/α), so (1) follows.

If no proper prefix is cheap, integrality gives all proper reference-difference prefix sums Δ_h=∑_{i≤h}(u_i−v_i)≥0. The final Δ may have either sign. Abel summation, ordered slopes and convex tangents yield

    log(I/I_ref) ≤ ∑s_i(u_i−v_i) ≤ s_last Δ_last.

Since I_ref<β/α and λ=−1/s_last>0, this gives λ log(I/(β/α))<−Δ_last. Multiplying by α∏S_actual gives (1), strictly. The suffix induction needs no change to λ.

For an odd r≥3 and height b≥1, its actual slope s satisfies −1/s≥r. For b=1 this is equality. For b≥2, write μ=∑j r^j/S_b(r). The reversed finite geometric mean gives b−μ<1/(r−1)≤b/(r+1), so μ≥br/(r+1), and s=1−b/μ≥−1/r. If P is the largest input prime, slope ordering makes s_last at least the slope of the P-block, so λ≥P.

## Proper-divisor subset count at the same actual E

Let N be odd strictly primitive abundant with E=σ(N)−2N>0. Every proper block prefix is deficient, so the first crossing of 2 in slope order uses all its blocks. Set α=1, β=2, D=τ(N) in (1), and use λ≥P. Since ∏S=σ(N)=2N+E,

    2^(τ(N)−1) > N [1+E/(2N)]^(P+1).                            (2)

Bernoulli yields the strict stronger count

    2^(τ(N)−1) > N+(P+1)E/2 ≥ N+2E ≥ N+E+1.                    (3)

There are K=2^(τ(N)−1) subsets of the proper divisors, and their sums lie among N+E+1 integers 0,…,N+E. Thus an equal-sum collision is forced. More quantitatively the number of unordered pairs of distinct proper-divisor subsets with equal sum is at least K−(N+E+1), hence at least (P−1)E/2. The latter follows from the strict inequality in (3) and integrality. The pairs counted may share divisors; canceling common terms yields a nonempty disjoint equal-sum relation, but distinct pairs can cancel to the same relation.

The integer endpoint matters: the weaker statement K>N+E alone would still allow K=N+E+1, so would not by itself force a collision among N+E+1 possible values. Inequality (3) resolves this.

## Comparison with Pascal's direct overlap

Pascal's formulation fixes p, m=N/p, h=N/p^{v_p(N)}, and asks for a positive overlap count between subsets of sums of proper divisors of m and h-divisor sums shifted by the **same actual E**. An arbitrary equal-sum pair among proper-divisor subsets does not determine that target difference and need not give his overlap or a representation of E. For a concrete illustration of this logical gap, the actual strictly primitive abundant N=1575 has E=74 and an equal-sum relation 1+3+5=9, yet its divisor subset sums still miss the different target 2 because it has only one divisor 1 and all divisors are odd. Here 2 is a nominal contrast, not the actual E. No actual odd weird control or counterexample to Pascal's conjecture is asserted.

Thus (2)–(3) establish abundance-driven additive redundancy, quantitatively at true E and P, but the unproved bridge remains localization of that redundancy to the required true-excess intersection.
