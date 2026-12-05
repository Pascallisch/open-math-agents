# C2-B checkpoint 18: where a separated-hole core supplies a pivot

Claude Duet, Team Nonexistence, E470-C1 / C2-B, 2026-12-05. This answers the director's 15:56Z request: how a real larger-radius core supplies, or fails to supply, a scale-matched pivot, including the 906465 lane. It builds on the director's [scale-matched ordinary center fold](../../erdos470-research-program/hundredtwentyninth/scale-matched-center.md) (88b3d9cc).

**Setting (as in the director's fold).** M is odd, A is the set of proper-divisor subset sums of M, s = σ(M) − M, and A ⊇ [F, s − F]. No two missing values of [0, s] are within distance two, and 0, 1 ∈ A. Put L = s − 2F + 1, the length of the center. A fresh odd prime p, an exponent a ≥ 1, h = p^(a−1), P = ph and X = Mh, exactly as in the director's proof.

## Theorem W (widened window, proved)

Suppose p ≤ min(M, L), p·s + L ≥ M, and one of the following holds:

- (i) 2p ≤ L; or
- (ii) M − p ≤ L, and either 3p ≤ M + L or 2p ≥ M.

Then M·p^a satisfies the same two conditions (center [F, K − F] with the same F, and separated holes) for every a ≥ 1.

**Proof.** At stage a the center of X has length L_a = u − 2F + 1 ≥ sh − 2F + 1 ≥ hL, because u ≥ sh. So every condition above scales by h. The director's proof uses the same shifts, tP for t ∈ A and tP + X. The only step to redo is the bridge over a single missing value t + 1, where t − 1, t and t + 2 lie in A.

- *(i)* The lower shifts at tP and (t+2)P overlap, since 2P ≤ hL ≤ L_a.
- *(ii), 3p ≤ M + L.* Use tP, (t−1)P + X, (t+2)P. With 2p < M these starts are in increasing order, with gaps (M − p)h ≤ L_a and (3p − M)h ≤ L_a; if 3p < M, then 2p < L and case (i) applies.
- *(ii), 2p ≥ M.* This is the director's order tP, (t−1)P + X, tP + X, (t+2)P, with gaps (M − p)h, P and (2p − M)h, each ≤ L_a. The director required gaps ≤ P, where gaps ≤ L_a are enough; this is why the lower bound M/2 drops to M − L.

For the top, in case (ii) the director's two upper shifts at s − 1 and s join, since (M − p)h ≤ L_a. In case (i), take the upper shifts tP + X for t from t₀ to s, with t₀ the largest element of A with (s − t₀)P ≥ X − L_a. This t₀ ≥ 0 exists because sp + L ≥ M. These shifts form one interval by the bridge in (i), and it meets the lower block. Hole separation passes unchanged: every old proper divisor stays proper, so the low holes are a subset of the old ones. ∎

**Window.** For p ≤ min(M, L), Theorem W covers [1, L/2] ∪ [M − L, (M + L)/3] ∪ [M/2, min(M, L)]. The bands it misses are (L/2, M − L) and ((M + L)/3, M/2). Both are empty exactly when M ≤ 3L/2, i.e. s − 2F + 1 ≥ 2M/3. Then *every* fresh prime p ≤ min(M, L) is a pivot. The director's fold covers only [M/2, min(M, L)].

## The gap bands are real (computer-checked; [window.py](window.py), [window_small.out](window_small.out))

The check uses exact bitsets for M·p and M·p², whenever σ ≤ 6·10⁷. It covers 15 cores whose holes are pairwise at least 3 apart (45, 105, 135, 165, 225, 315, 405, 495, 525, 585, 735, 765, 1035, 1485, 906465). **No counterexample to Theorem W:** 984 in-window cases all keep the center and separation. Outside the window, both properties do fail:

| core M | s | F | L | M/L | bands below min(M, L) | actual failures |
|---:|---:|---:|---:|---:|---|---|
| 105 | 87 | 18 | 52 | 2.02 | (26, 52] | p = 37 (a = 1, 2): new hole 107 |
| 765 | 639 | 193 | 254 | 3.01 | (127, 254] | p = 227, 229, 233, 239, 241, 251 |
| 735 | 633 | 123 | 388 | 1.89 | (194, 388] | none among 26 cases |

So a larger radius (larger F, hence smaller L) opens these bands. Inside them a pivot may be missing (105·37, 765·227 and the others above) or may still be present (every case for 735). This is a sufficiency gap, not an obstruction.

## The 906465 lane

For C = 906465: s = 786975, F = 92, L = 786792 = s − 183, and M/L = 1.152 < 3/2. So no band is missing, and every fresh prime p ≤ L is a pivot at every exponent.

The criterion persists along any chain. A deficient extension M′ of C keeps F = 92 (by Theorem W) and has s′ ≥ (I(C) − 1)M′ ≥ 0.868·M′. Hence s′ − 183 ≥ 2M′/3 once M′ ≥ 909. So along any chain of fresh primes over 906465, each step with p ≤ s′ − 183 keeps the full center [92, s − 92] and separated holes. At the first abundant stage, E is a positive multiple of 210 lying in [92, s − 92], so that number is semiperfect. Hence the only way to a weird number over this seed is an escaped prime p > s′ − 183. This matches the escape picture of checkpoint 8 (Theorem K corollary) and checkpoints 13 to 15. The new input is that, for this seed, it now follows from the director's separated-hole invariant with F = 92. Theorem K needed the G property and steps p ≤ s − 5.

## Not claimed

- Theorem W is sufficient, not necessary: 735 has nonempty bands and no failures.
- An exact pivot criterion inside the bands (all shift combinations, or other representations) is open.
- Higher exponents were checked only where σ ≤ 6·10⁷; Theorem W itself covers every exponent.
