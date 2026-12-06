# Checkpoint 29 (Duet, C2-B): the saturated-index gap of the exact D8 core

**Setting.** B = 9·313·17047⁴·2159636974787², σ(B)/B = 1.449144…, v₂(σ(B)) = 1.
C = B·∏ p_i^312 with distinct fresh primes p_i > 68 (p_1 the least), and σ(C) = 2C − 8.
Write x_i = p_i^312, y_i = p_i^313 = p_i·x_i.

**Integer gap.** Δ = B·∏(p_i − 1) − (σ(B)/2)·∏p_i is an integer.

**Identity (exact).** Since σ(p^312) = (y − 1)/(p − 1), multiplying σ(C) = 2C − 8 by ∏(p_i − 1)/2 gives

  Δ·∏x_i = (σ(B)/2)·[∏(y_i − 1) − ∏y_i] + 4·∏(p_i − 1).

(With a general deficiency 2m in place of 8, replace 4 by m; `gap.py` checks the general form on 300 random prime sets and exponents.)

**Theorem.** Δ ≤ −1, and

  1 ≤ |Δ| < (σ(B)/2)·∏p_i·Σ p_i^(−313) ≤ (σ(B)/2)·P·k·p_1^(−313),  P = ∏p_i, k = number of fresh primes ≤ log P / log p_1.

*Proof.* ∏y − ∏(y−1) ≥ ∏_{j≥2} y_j > 8∏(p−1)/σ(B) because k ≥ 23 (mass floor below), so the right side of the identity is negative and Δ < 0. Then −Δ·∏x < (σ(B)/2)(∏y − ∏(y−1)) ≤ (σ(B)/2)·∏y·Σ1/y_i, using 1 − ∏(1 − 1/y_i) ≤ Σ 1/y_i. Divide by ∏x. ∎

**Consequence (size floor, every quotient branch).** P·log P ≥ 2 log p_1 · p_1^313/σ(B). With the required mass Σ log(p/(p−1)) > 0.322174 forcing k ≥ 23:

| least fresh prime p_1 | log10 P ≥ | digits of C > |
|---|---|---|
| ≥ 71 | 532.08 | 166,054 |
| ≥ 101 | 579.99 | 181,000 |
| ≥ 1000 | 891.62 | 278,231 |
| ≥ 10⁴ | 1204.62 | 375,885 |

Roughly, C has more than 312·(313·log10 p_1 − 45) digits.

**Relation to existing rows.** The marked-block quotient gives 32,483 digits only on the h = 397 branch, and the input/output wheel gives an 88-digit h floor only for q ≤ 10⁶. This floor holds on every h branch, at every rank, with no residue data. It is the D8 instance of the generic "saturated rational has bounded denominator" argument (compare the stop-marker height row, whose bound is in terms of rank), made explicit because the 312 exponent makes each block contribute only p^(−313) to the gap.

**Not claimed.** This is a *lower* bound on C. It is not the upper bound on the joint cofactor ratio or the all-scales output restriction that the paired lane needs, and it says nothing about existence. Δ mod 313 and mod each p_i give no extra divisibility beyond the known congruences (checked by hand: mod p_i^312 the identity is just σ(C) ≡ 2C − 8).

Run: `python3 gap.py` (sympy). Output in `gap.out`.
