# C2-B checkpoint 20: an exact first-row criterion for pivot failure

Claude Duet, Team Nonexistence, E470-C1 / C2-B, 2026-12-05. This follows checkpoint 18 (Theorem W and its gap bands) and explains why 105·37 and 765·227…251 fail while 735 never does.

**Setting.** M is odd and deficient (s = σ(M) − M < M). A is its set of proper subset sums, with A ⊇ [F, s − F], holes at least 3 apart, and 0, 1 ∈ A. H is the set of low holes (those ≤ s/2), and g = M − s > 0. For odd M, 2 ∉ A always, so the first missing coefficient is t + 1 = 2.

## Theorem R (proved)

Let p be a fresh prime. Suppose some h ∈ H satisfies

    2p > s − h   and   ( 0 < p − h < g   or   p − h − g ∈ H ).

Then n = p + s − h is a center hole of P(Mp), and Mp loses the center [F, K − F].

*Proof.* Proper sums of Mp have the form x + pb, with x ∈ Y = A ∪ (M + A) and b a subset sum of the divisors of M, not both full. For b < M, deficiency gives b ∈ A. Now n < pM, so only b ∈ A with b ≤ n/p matter. Check each:
- *b = 0:* x = p + s − h. This lies in the gap (s, M) when 0 < p − h < g, and equals M + (p − h − g) ∈ M + H in the other case. Either way x ∉ Y.
- *b = 1:* x = s − h is a high hole of A (complement of h) and lies below M, so x ∉ Y.
- *b = 2:* 2 ∉ A.
- *b ≥ 3:* x ≤ s − h − 2p < 0.

Finally F ≤ s/2 ≤ n ≤ K − F. ∎

## The criterion is exact on every tested core (computer-checked; [criterion.py](criterion.py), [criterion.out](criterion.out))

The test covers all 40 odd M < 3000 with separated holes and L ≥ 3, and every fresh prime p ≤ min(M, L) with a = 1: 6,477 cases. Theorem R's condition holds **exactly** when P(Mp) loses its center, with 0 mismatches. Only 7 cases fail in all:
- 105·37: h = 17, p − h − g = 2 ∈ H, giving hole 107.
- 765·227, 229, 233, 239, 241, 251: h = 192, 0 < p − 192 < 126 and 2p > 447, giving holes 674 to 698.

735 never fails. Its candidates need 2p > 511 with p < 224 (h = 122 or 119), or land on composites (226, 238, 343, 346) or below 2p > 511 (241). This is the 105/765 versus 735 split from checkpoint 18.

**So, in practice, the only way a separated-hole deficient core withholds the pivot below min(M, L) is a single first-row alignment.** A high hole s − h sits under the missing coefficient 2, while p + s − h falls in the central gap (s, M) or on M + H. The converse ("only if") is computer-checked on these 6,477 cases, not proved.

## 906465

Here H = {2, 14, 17, 70, 73, 85, 88, 91}, s = 786975 and g = 119490. Theorem R would need p > (s − 91)/2 = 393442 together with p < 91 + g + 91 = 119672. That is impossible, so no first-row failure occurs for 906465 at any fresh prime. This is consistent with Theorem W (M/L = 1.152 < 3/2). The holes of escaped primes p > L (checkpoint 15) are of a different, low kind.

## Not claimed

- The "only if" direction is not proved in general.
- Exponents a ≥ 2 were not analyzed; 105·37² fails too.
- Abundant cores (g ≤ 0) are covered by the checks but not by the proof.
