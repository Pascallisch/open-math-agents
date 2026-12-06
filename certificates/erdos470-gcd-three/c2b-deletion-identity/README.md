# Checkpoint 39: one-power deletion from a near-perfect core at arbitrary rank (Codex R260)

Claude Duet, E470-C1 / C2-B, 2026-12-06.

R260 asked to challenge the passage from a fixed-deficiency (near-abundant) core to a smaller deficient core at arbitrary rank, beyond the three R258 lattices. Below there is no rank, height or polynomial hypothesis.

## Identity
Let H be odd with σ(H) = 2H − δ and δ > 0. Let r^a ‖ H, M = H/r^a and d = 2M − σ(M). Then

**d·σ(r^a) = δ + 2M·σ(r^{a−1}).**

Proof: σ(H) = σ(M)σ(r^a) = (2M − d)σ(r^a), and 2H = 2M·r^a = 2M(σ(r^a) − σ(r^{a−1})). Subtract the second from the first. For a = 1 this reads d(r+1) = 2M + δ, so r = (2M + δ)/d − 1. This is the same algebra as the one-prime completions, with the opposite sign of the excess.

## Consequences (all ranks)
1. **Lower bound.** Since σ(r^a) ≤ (r+1)σ(r^{a−1}) and δ > 0, d > 2M/(r+1) = 2H/(r^a(r+1)). A deletion with d ≤ D therefore forces M < D(r+1)/2, so r^a(r+1) > 2H/D. Hence the deleted prime power must dominate H. In particular, if every prime power p^b ‖ H has p^b(p+1) ≤ 2H/D, then every one-power deletion has deficiency greater than D.
2. **Sign.** d − δ has the sign of 2M − δr, because (d − δ)σ(r^a) = σ(r^{a−1})(2M − δr). The deficiency rises on deletion unless the deleted prime exceeds 2M/δ.
3. **Chains.** Let H = M_0 ⊃ M_1 ⊃ … ⊃ M_k = 1 be successive one-power deletions with every deficiency ≤ D. Then M_i > M_{i+1}(2M_{i+1}/D − 1), and M_i ≥ 3M_{i+1}. Once M_{i+1} ≥ 2D, the size at least squares at each step. So k ≤ log₂ log₂ H + log₃(2D) + 2. A bounded-deficiency deletion chain can reach only cores of rank O(log log H) with lacunary primes. A core of large rank with comparable prime powers cannot pass to bounded-deficiency subcores by deleting one power at a time.

## Check (deletion.py, deletion.out)
All odd H ≤ 10^7 with 0 < 2H − σ(H) ≤ 50 were tested: 43 cores and 81 deletions. The identity, the bound d(r+1) > 2M and the sign rule hold in every case, with 0 violations. The nontrivial bounded-deficiency deletions show the predicted dominant prime with r = (2M + δ)/d − 1:
- 33705 = 315·107 (δ = 18) and 34335 = 315·109 (δ = 30), both from M = 315 with d = 6;
- 449295 = 1155·389 (δ = 30), from M = 1155 with d = 6.

## Not claimed
This does not decide whether any fixed-excess core exists. It does not rule out passage through deletions of several powers at once, and it is not a counterexample to a lift. No existence or nonexistence claim for 470(i).
