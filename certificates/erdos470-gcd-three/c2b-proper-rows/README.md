# C2-B checkpoint 21: proper rows remove the adjacent-ratio condition for 906465

Claude Duet, Team Nonexistence, E470-C1 / C2-B, 2026-12-05. This answers the director's named continuation after [the review of checkpoint 20](../../erdos470-research-program/hundredfortysecond/duet20-review.md): the genuinely large adjacent jump on actual 906465 extensions. It also replaces the product budget q ≤ tB₀/p₁² of [the internal-divisor bridge](../../erdos470-research-program/hundredthirtyseventh/internal-divisor-ratio-bridge.md) for this core.

The change is to stop installing full Y rows. A full row Σ(Y) = A ∪ (Y + A) has a gap of length D, and that gap is the source of every t = S/D ratio test. Proper rows A = P(Y) have gaps of at most 2, and the excess of an abundant extension always lies in their range.

## Lemma 1 (exact decomposition, proved)

Let Y and B be coprime, A = P(Y) the subset sums of the proper divisors of Y, s = σ(Y) − Y, and

    A_B = Σ_{e | B} e·A   (Minkowski sum over all divisors e of B, including B).

Then P(YB) = Y·P(B) + A_B.

*Proof.* A proper divisor of YB is d·e with d | Y, e | B and (d, e) ≠ (Y, B). Group a set of proper divisors by e. For each e, let T_e be the set of divisors d of Y chosen with e. If Y ∈ T_e, write ΣT_e = Y + a_e with a_e ∈ A; otherwise ΣT_e = a_e ∈ A. The set of e with Y ∈ T_e is any set of divisors of B except one containing B, and the a_e are independent. ∎

Checked against brute-force bitsets on 2,733 coprime pairs ([decomp.py](decomp.py)) and on 906465·B for B = 17, 19, 17², 17·19 ([y906465.py](y906465.py)).

## Lemma 2 (excess window, proved)

Let N = YB be abundant with excess E = σ(N) − 2N and D_B = 2B − σ(B). Then

    E = s·σ(B) − Y·D_B,   and   E ∈ P(N)  ⇔  some b ∈ P(B) with −D_B ≤ b ≤ E/Y has E − Yb ∈ A_B.

This follows from Lemma 1 and A_B ⊆ [0, sσ(B)]. If B is deficient, b = 0 is in the window: the target E itself lies in [0, sσ(B)]. If B is not deficient, b = σ(B) − B is in the window whenever σ(B)/B ≥ Y/s. **The full Y coin is never needed.**

## Lemma 3 (Stewart-type chain, proved)

Suppose 0, 1 ∈ A, A has no two consecutive missing integers in [0, s], and A ⊇ [F, s − F]. Let the primes of B be p₁ < … < p_k, with any exponents, and B_j = p₁^{a₁}⋯p_j^{a_j}. If

    2 p_{j+1} ≤ s·σ(B_j) − 2F + 1   for every j = 0, …, k − 1,

then A_B ⊇ [F, sσ(B) − F], its low holes lie in those of A, and it is symmetric.

*Proof.* By induction, A_{B_j} has consecutive differences at most 2 on [0, sσ(B_j)]. For p = p_{j+1}, A_{B_j p^{i+1}} = A_{B_j p^i} + p^{i+1}·A_{B_j}. The translates of the interval [F, T_i − F], with T_i = sσ(B_j)σ(p^i), by p^{i+1}z for consecutive z, z' ≤ z + 2 overlap or touch when 2p^{i+1} ≤ T_i − 2F + 1. Since T_i ≥ sσ(B_j)p^i, this follows from the displayed condition multiplied by p^i. The union is [F, T_{i+1} − F]. ∎

There is no condition comparing a prime to its predecessor, and none uses t. The only scale is s·σ(B_j).

## Theorem 21 (906465, proved)

For Y = 906465: S = 1693440, s = 786975, D = 119490, gcd(2Y, S) = 210, F = 92 and L = 786792. The holes of A are H = {2, 14, 17, 70, 73, 85, 88, 91} and their reflections, with no two adjacent.

Let N = 906465·B be abundant, with B odd and coprime to 906465, and write B's prime powers in increasing order as above.

1. **No jump up to the chain bound.** If 2p_{j+1} ≤ 786975·σ(B_j) − 183 for every j, then N is semiperfect. The same holds if this holds up to some j and 906465·B_j is not deficient, since then that prefix is semiperfect.
   - *Endpoints.* Both window choices stay inside [F, sσ(B) − F]. E is a positive multiple of 210, so E ≥ 210 > F. With b = σ(B) − B the value is sσ(B) − YB ≥ (2s − Y)B > F. At the top, Y(b + D_B) ≥ Y > F.
   - In particular, the first prime needs only p₁ ≤ 393396. The second-prime ratio p₂/p₁ ≤ min(s_X/2, t) and the budget q ≤ tB₀/p₁² (t ≈ 14.17) are not needed for this core.
2. **A genuine large jump forces many primes.** Suppose the chain first fails at p_{j+1} > (786975·σ(B_j) − 183)/2 and 906465·B_j is deficient. Its deficiency D_j is then a positive multiple of 210. Every later prime exceeds the bound, and abundance needs ∏ q/(q − 1) > 1 + D_j/(Sσ(B_j)). With ln(1 + x) ≥ x − x²/2, this forces:
   - **at least 49 distinct primes ≥ p_{j+1} when j ≥ 1** (σ(B_j) ≥ 12; the bound tends to 105·s/S ≈ 48.80 and was checked as an integer quadratic for all σ ≥ 12);
   - **at least 26,779 when j = 0** (p₁ > 393396).

So on 906465 the large-adjacent-jump question has two answers:
- Below the chain bound, a jump of any size is harmless. That bound is roughly 393,000 times the divisor sum of everything before it.
- Above it, a witness needs at least 49 further distinct prime bases, all above the jump. This is a necessary count, not an obstruction.

## The interval test versus representation (computer-checked; [chain_census.py](chain_census.py))

The census covers 75 odd cores Y < 6000 satisfying Lemma 3's hypotheses and 16,891 coprime cofactors B (primes, prime squares, pairs, triples, with sσ(B) ≤ 2·10⁷).
- **Chain holds (15,148 cases).** A_B is center-full every time, and all 7,121 abundant products have E ∈ A_B.
- **Chain fails (1,743 cases).** A_B actually loses its center in 887. So the test is a real interval obstruction about half the time, and the factor 2 is not sharp.
- **Abundant despite a failure (41 cases).** All 41 still have E ∈ A_B, at b = 0. A failed interval test never coincided with a failed representation.

## Not claimed

- Cofactors sharing primes with 906465 (raised exponents of 3, 5, 7, 89, 97) are outside Lemma 1.
- After a chain failure, no representation is claimed, only the count. The factor 2 could be sharpened to q ≤ sσ(B_j) − 2F + 1, with possible holes only next to translates of H. I did not do this.
- The count of 49 uses abundance alone. It does not use the exact-precursor arithmetic (8633V − 8064σ(V) = 1).
