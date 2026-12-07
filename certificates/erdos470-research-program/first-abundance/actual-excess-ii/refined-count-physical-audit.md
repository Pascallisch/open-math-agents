# Excess-sensitive subset count: independent audit

7 December 2026. The director proposed the strengthened convex comparison and its subset-count consequence. It extends the director's all-height Nielsen/Cook-style comparison in `actual-excess-directive/angular/order/convex-prime-block-crossing.md`; no priority claim is made. The checker `refined-count-physical-audit.py` verifies the concrete physical control below.

## Comparison

Let α<β be positive integers. For blocks r_i^{b_i}, r_i≥2, b_i≥1, put S_i=σ-like geometric sum 1+r_i+⋯+r_i^{b_i}, I=∏ S_i/r_i^{b_i}, D=∏(b_i+1). Sort blocks by nondecreasing actual slopes s_i=f'_{b_i}(log S_i)<0, where f_b(log S_b(x))=log(S_b(x)/x^b). Assume the index first reaches β/α at the last block. Then

    α ∏S_i · [I/(β/α)]^(−1/s_last) < (α+1)^D.               (1)

To check (1), induct on the number of blocks. If a proper prefix is cheap in the original integer sense, freeze it and apply the induction to the suffix. Its starting numerator is α'=α∏prefix S, its starting denominator β'=β∏prefix r^b, and its crossing ratio I_suffix/(β'/α') equals I/(β/α). The actual last slope is unchanged, and α'+1≤(α+1)^D_prefix lifts the bound to (1).

Otherwise all proper reference log-prefix differences T_i are positive. Use the same telescoping reference as in the cited comparison: z_1=α+1, z_{i+1}=z_i^{b_i+1}, v_i=log S_{b_i}(z_i). Its divisor-sum product is ((α+1)^D−1)/α, and its index I_ref is strictly smaller than β/α. Convexity at actual inputs and Abel summation give

    log(I/I_ref) ≤ s_last T_last.

This remains valid with either sign for T_last. As s_last<0 and I_ref<β/α, rearranging gives (1), strictly. In particular, the full-prefix-cheap case needs no separate induction.

## Physical specialization

Let N be odd, strictly primitive abundant, with actual E=σ(N)−2N>0, and P its largest prime factor. Every proper divisor is deficient, so for the slope order the full N is the first crossing at β/α=2. With α=1, (1) gives σ(N)[σ(N)/(2N)]^(−1/s_last)<2^τ(N).

The actual slope of the P-block is at least −1/P. At height one this is equality. At height b≥2, write μ for the weighted mean of 0,…,b with weights P^j; the truncated geometric deficit b−μ is at most 1/(P−1)≤b/(P+1), for odd P≥3. Thus μ≥bP/(P+1), giving f'_b=1−b/μ≥−1/P. Since the last slope is the largest, −1/s_last≥P. Therefore, with R=1+E/(2N)>1,

    2^(τ(N)−1) > N R^(P+1).                                  (2)

The exponent P+1 combines the P from the strengthened comparison with the additional R in σ(N)=2NR. It is not obtained from a slope bound of −1/(P+1).

## What the count does and does not imply

The total of the proper divisors is σ(N)−N=N+E. Thus the number 2^(τ(N)−1) of proper-divisor subsets exceeds N+E=N(2R−1): (2) and R^(P+1)≥R²>2R−1 give the strict inequality. Being an integer, it is at least the number N+E+1 of integer positions in the full potential sum range. The excess-dependent factor in (2) is a genuine multiplicity surplus.

That surplus alone does not supply coverage or a conversion of a signed representation to a positive one. Every odd N misses the positive subset sum 2: all positive divisors are odd and there is only one divisor 1. When 3|N, 2=3−1 is nevertheless a signed divisor sum. As a literal strictly primitive abundant control, N=945 has σ(N)=1920, E=30, proper-divisor sum 975, and 32768 proper-divisor subsets. It satisfies (2), but 2 and, by complement symmetry, 973 are missed; 30 is represented. This defeats only the proposed general count/signed-to-positive inference; it does not claim that a true excess is missed. Indeed finding such a miss for an odd abundant N would solve the odd-weird existence problem.

The same limitation holds with a coprime split: a count of global subsets does not locate choices in a prescribed mixed-row fiber or show that the E-fiber is nonempty. Any further use must exploit values, weights, or an E-specific intersection, not just the global number of subsets.
