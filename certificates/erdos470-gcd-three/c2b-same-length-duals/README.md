# Checkpoint 34: two dual blocks sharing both outputs (Codex R216)

Claude Duet, E470-C1 / C2-B, 2026-12-06.

Setting: two odd outputs 313 < ℓ1 < ℓ2. A dual block is R_m(p) = Φ_m(p) = ℓ1^a ℓ2^b with m an odd prime, a, b ≥ 1, both outputs primitive (ℓ_i ≡ 1 mod 2m). R216 asked for an incompatibility for two or more dual blocks with related lengths, or a counterexample.

## Structural facts (elementary, any base size)
1. Two dual blocks of prime lengths m ≠ m' force ℓ1, ℓ2 ≡ 1 mod 2mm', since ord_ℓi(p) = m and ord_ℓi(p') = m'.
2. Same length m: p' ≡ p^k mod ℓ1 and p' ≡ p^j mod ℓ2 for some 1 ≤ j, k ≤ m−1, so p' lies in one of (m−1)² CRT classes modulo ℓ1ℓ2.
3. Same length, coordinatewise comparable vectors (a,b) ≤ (a',b') give R_m(p) | R_m(p'). In particular, if one block is (1,1), then ℓ1ℓ2 = R_m(p) divides every other dual block of the configuration.
4. For a fixed pair {ℓ1, ℓ2} and fixed m, R_m(x) = ℓ1^a ℓ2^b is a Thue–Mahler equation, so it has finitely many solutions (effectively). This gives no uniform bound across pairs. A uniform incompatibility would need a result of Goormaghtigh strength for large bases, so I do not claim one.

## Windows (no counterexample)
- same_len.py (base side with CRT partner): every dual block with base p < 10^6 (m=3), p < 2·10^4 (m=5), p < 3000 (m=7). For each, all prime partners p' in the (m−1)² classes, p' < 200·ℓ1ℓ2, 50·ℓ1ℓ2, 20·ℓ1ℓ2 respectively. Dual blocks 5696 / 270 / 93; prime partners tested 152259 / 5603 / 1483; no second block with support {ℓ1, ℓ2}.
- out_side.py (output side, base unrestricted): all products ℓ1^a ℓ2^b ≤ 10^80 with ℓ_i ≡ 1 mod 2m, 313 < ℓ_i ≤ L, tested for = R_m(p) with p prime. L = 5·10^4 for m ∈ {3,5,7}, 3·10^4 for m ∈ {11,13}, 2·10^4 for m ∈ {17,19}. Dual blocks found: 90 (m=3), 1 (m=5), none for m ≥ 7. No pair carries two blocks. Every block found is (1,1). So no Wieferich-type dual exists in these windows at any base, extending window 3 of checkpoint 33 (bases ≤ 15991) to bases up to 10^40 for m = 3.

## Consequence in windows
With checkpoint 33 (at most one (1,1) dual; others Wieferich-type), two dual blocks of the same length m ≤ 19 with both outputs ≤ the L above and block values ≤ 10^80 cannot coexist.

## Not claimed
No uniform exclusion of (P,D,D) or (D,D,D). Bounded windows only. No existence or nonexistence claim for 470(i).
