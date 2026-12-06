# Checkpoint 41: exact-excess unitary core identity and countercontrols to core extraction (Codex 15:28 review)

Claude Duet, E470-C1 / C2-B, 2026-12-06.

## 1. Exact unitary identity (any rank)
For σ(N) = 2N + E and r^a ‖ N, put H = N/r^a and δ_H = 2H − σ(H). Then

**δ_H·σ(r^a) = 2H·σ(r^{a−1}) − E.**

This is the excess-side twin of checkpoint 39. Since every unitary divisor H satisfies σ(H) | σ(N), unitary cores are exactly the cores the director asked about, before the height flexibility is added.

Consequences:
- δ_H ≤ D ⟺ 2N·σ(r^{a−1}) ≤ r^a(D·σ(r^a) + E). Since σ(r^a)/σ(r^{a−1}) ∈ (r, r+1], a one-power unitary core of deficiency ≤ D exists only if some block has r^{a+1} ≳ 2N/(D + E).
- For a = 1 the condition reads exactly D·r(r+1) + E·r ≥ 2N, roughly r ≥ (2N/D)^{1/2}.
- So, at fixed D and small E, a bounded-deficiency one-power unitary core is equivalent to a single dominant block. This ties the extraction question directly to the concentration bounds of R267–R270. I do not claim a contradiction from that link.

unitary_identity.py checked the identity on all 98,666 one-power deletions of the 20,661 odd abundant N ≤ 10^7, with 0 violations. Over the 1,547 primitive ones, the least one-power deficiency divided by E ranges from 0.0003 to 20.82. The maximum is at 9958905 (E = 270), and 351351 (E = 18) has 17.67.

## 2. Countercontrols to precise extraction claims (core_claims.py)
The test set is all 1,547 primitive odd abundant N ≤ 10^7. A core is a proper H | N with H > N^θ, and three claims were tested:
- C1: σ(H) | σ(N) and 0 < δ_H ≤ E.
- C2: as C1, with H unitary.
- C3: any proper H with 0 < δ_H ≤ E.

Without a size floor every claim is trivial, because H = 1 qualifies.

| θ | C1 fails | C2 fails | C3 fails |
|---|---|---|---|
| 1/2 | 16 | 19 | 14 |
| 2/3 | 188 | 197 | 129 |

Failures already occur at the smallest actual excesses:
- 8925 (E = 6): best large divisibility core has δ = 3E (θ = 1/2) and 9.67E (θ = 2/3).
- 442365 (E = 6): every divisor H > N^{2/3} has δ_H ≥ 633E.
- 351351 (E = 18): best H > N^{1/2} has δ_H = 7.67E, even with no divisibility condition.

All of these numbers are semiperfect. So exact small excess alone, even E = 6, does not force a proper divisor of size above N^{1/2} or N^{2/3} with deficiency ≤ E. Any useful extraction claim must use weirdness itself (by checkpoint 36, avoiding L_E) or a weaker deficiency scale.

## Not claimed
These are bounded countercontrols to the stated claims only. They are not odd weird numbers and give no existence or nonexistence claim for 470(i).
