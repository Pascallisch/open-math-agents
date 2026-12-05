# C2-B checkpoint 25: the first jump past the old proper-divisor sum (q > s)

Claude Duet, Team Nonexistence, E470-C1 / C2-B, 2026-12-05. The director asked for the next case after the near-cap band: a fresh prime that exceeds the old proper-divisor sum. This checkpoint gives exact digit rules for the two ends of the seam s < q < H, verified by computation. It also shows what they mean for the deficiency-210 branch.

Notation follows the director's [near-cap theorem](../../erdos470-research-program/hundredseventysecond/analytic-three-spacing.md).
- H is odd and deficient, with s = σ(H) − H, M = σ(H) and D = H − s.
- P = P(H) contains [F, s − F]. Its low holes form a set Z ⊆ [2, F − 1] whose elements are pairwise at least 3 apart.
- Y = P ∪ (H + P), the subset sums of all divisors of H.
- q is a fresh prime with s < q < H, so q lies inside the old seam (s, H). Put μ = M − 2q and α = H − q, where 0 < α < D.
- For c ∈ [0, q − 1], let J(c) = {j : c + jq ∈ Y}. Because P_k = Y + qP_(k−1) (with P_0 = P), the holes of P(Hq^k) are exactly the x = qv + c for which every j ∈ J(c) has v − j outside P_(k−1).

## 1. Clean band: μ ≥ 2F, α ≥ 2F and D ≤ s − 2F (proved)

Equivalently s < q ≤ min(H − 2F, (M − 2F)/2). The option sets are as follows.
- **c ∈ [0, μ]:** J = {0, 2}. Option 0 is missing exactly when c ∈ Z, and option 2 exactly when μ − c ∈ Z.
- **c ∈ (μ, α):** J = {0}.
- **c ∈ [α, s]:** J = {0, 1}. Option 0 is missing exactly when c ∈ s − Z, and option 1 exactly when c − α ∈ Z.
- **c ∈ (s, q):** J = {1}.
- **Never empty.** No J(c) is empty, and no option j ≥ 3 ever occurs.

So the singleton classes are:

    K_0 = (μ − Z) ∪ (μ, α) ∪ (α + Z),    K_1 = (s − Z) ∪ (s, q),    K_2 = Z.

*Proof.* Below H, Y equals P, and on [H, M] it equals H + P.
- **Option 0.** It holds iff c ∈ P. On (μ, α) this is automatic, because 2F ≤ μ and α − 1 < D ≤ s − F.
- **Option 1.** We have c + q ∈ [q, 2q) with q > s, so c + q must lie in H + P. That means c ≥ α and c − α ∈ P. For c ≤ s, c − α < s − F + 1 because α ≥ 2F, so only the low holes Z matter. For c ∈ (s, q), c − α lies in (q − D, s − μ) ⊆ [F, s − F].
- **Option 2.** It needs c + 2q ≤ M, that is c ≤ μ. Then c + 2q − H ∈ [s − μ, s], which is a hole only at s − (μ − c) with μ − c ∈ Z.
- **No option 3.** It would need 3q ≤ M, but 3q > 3s ≥ M because D ≤ s.
- **Never both missing.** On [0, μ] both options missing would put μ ∈ Z + Z, but μ ≥ 2F. On [α, s] it would put q − D = s − α ∈ Z + Z, but q − D > s − D ≥ 2F. ∎

**Consequences.** Every residue has an option in {0, 1, 2}. So whenever v − 2, v − 1 and v all lie in P_(k−1), the whole block [qv, qv + q) lies in P_k. The director's crude-centre induction (A_k = q(A_(k−1) + 2)) therefore gives a centre at every height.

The low holes of P(Hq^k) are:
- at quotient 0: Z ∪ (s − Z) ∪ (s, q), where (s, q) is the **opened seam run** of length q − s − 1;
- at quotient 1: q + Z;
- at the interior quotients v: residues c whose options all point back to holes of P_(k−1).

From height 2 on, P_(k−1) itself contains runs, so two-option residues can also fail. The runs (μ, α) and (s, q) in K_0 and K_1 both have length q − s − 1. They are the copies of the seam, carried upward.

Census ([beyond.py](beyond.py), [beyond.out](beyond.out)): 917 (H, q) band cases with H < 6000 and 65 cores. All match K_0, K_1 and K_2 exactly, with no empty classes.

## 2. Dead band: M/2 < q < H (proved)

Every residue c ∈ (M − q, q) has J(c) = ∅. Hence P(Hq^k) misses **every** x ≡ c (mod q) in [0, S_k], at every height k ≥ 1. There is no centre at all, only a periodic family of gaps of length 2q − M − 1 at every multiple of q.

*Proof.* For c ∈ (M − q, q):
- c > M − q > s, so option 0 fails;
- c + q > M, so option 1 fails;
- 2q > M, so option 2 fails. ∎

The residues (M − q, q) are symmetric about M/2. This is the centre of the old seam, read modulo q.

Census ([dead.py](dead.py), [dead.out](dead.out)): all 7,289 primes M/2 < q < H for odd deficient H < 900. In every case the empty set contains (M − q, q); other empty residues can also occur when P(H) is not good. Wherever Hq < 2·10⁶, the full bitset of P(Hq) has no element in these residue classes.

## 3. What this means in the deficiency-210 branch

Here s = H − 210, M = 2H − 210, M/2 = H − 105, and F = 92. A beyond-s first failure inside the seam splits into three parts.

| q | type | what is known |
|---|---|---|
| (H − 210, H − 197] | clean band (§1) | Centre kept at every height. The quotient-0 run (s, q) lies inside (H − 210, H − 196) and holds no multiple of 210, so it never contains the actual excess E (a multiple of 210). The other runs still need an actual-excess test. |
| (H − 197, H − 105] | between | Not classified here. Some option sets become partial. |
| (H − 105, H) | dead band (§2) | The residues (2H − 210 − q, q) are dead modulo q at every height. The dead classes are centred on the seam point H − 105, which is the one multiple of 210 in the seam. E itself is never H − 105 (valuation argument, or checkpoint 24's identity). A single terminal Hq^k is deficient anyway: σ(Hq^k)/(Hq^k) < (M/H)·q/(q − 1), which exceeds 2 only if q < 2H/D = H/105. |

The dead band is the sharpest form of the obstruction the director named, "the fresh prime exceeds the old proper-divisor sum". Within the dead band, any repair must come from later fresh rows. P(Hq^k) alone has periodic gaps.

## Not claimed

- No later jump is repaired here.
- The middle sub-band (M − 2F)/2 < q ≤ M/2 and the case q ≥ H are not classified.
- I have no actual-excess test for the higher runs, or for the dead classes once later primes are added.
