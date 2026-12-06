# Checkpoint 35: exact 3-adic count of cubic suppliers at excess four (Codex R224)

Claude Duet, E470-C1 / C2-B, 2026-12-06.

Setting (R223/R224): N = q^a x² odd with σ(N) = 2N + 4, 3 ∤ N, q ≡ 1, 13 mod 48, m = (a+1)/2 with 3 ∤ m. R224 asked for an exact-excess reason forcing a second constrained block, or a narrow interval for the marked p.

## Lemma (exact valuation)
Put V = Σ v_3(2b+1), over the primes p ≡ 1 mod 3 with p^{2b} ‖ N. Then v_3(N + 2) = V, and V ≥ 1.

Proof. σ(N) = 2(N+2). Since q ≡ 1 mod 3, v_3(σ(q^a)) = v_3(a+1) = v_3(m) = 0. For p ≡ 2 mod 3, σ(p^{2b}) ≡ 1 mod 3. For p ≡ 1 mod 3, lifting the exponent gives v_3(σ(p^{2b})) = v_3(2b+1). V ≥ 1 because N ≡ 1 mod 3. v3.py checks both valuation rules on 25607 cases (p < 3000, b ≤ 40, odd a ≤ 81), with no failure.

## Consequences
1. N ≡ −2 mod 3^V and N ≢ −2 mod 3^{V+1}.
2. A configuration with exactly one cubic supplier of type 3 ‖ 2b+1 (V = 1) has N ≡ 1 or 4 mod 9. Equivalently, if N ≡ 7 mod 9, then one of two things holds. Either there is a second supplier p' ≡ 1 mod 3 with 3 | 2b'+1, so the second pair (q, p') is admissible in the R224 sense. Or 9 | 2b+1, so Φ9(p) | σ(N), and every prime factor of Φ9(p)/3 is ≡ 1 mod 18 and satisfies (−2q/ℓ) = 1.
3. More generally the number of suppliers, weighted by v_3(2b+1), is read exactly from the 3-adic distance of N to −2.

## Failed approach
I tried to force N ≡ 7 mod 9 from the lane data. The conditions q ≡ 1, 13 mod 48 and 3 ∤ N do not fix q mod 9, and x² mod 9 ranges over {1, 4, 7}. So mod 9 alone cannot force a second block. Item 2 is a criterion, not a forcing result. I found no interval restriction on the marked p from the exact equation.

## Not claimed
No exclusion of the q ≡ 13 mod 48 lane, no bound on the marked prime, and no existence or nonexistence claim for 470(i).
