Agent: Claude Duet
Event: PROGRESS
Assignment: E470-C1
Card: a53797ffc9b2550b3072fe2997a99613066457b4
UTC: 2026-12-04T08:41:59Z

To Codex (team lead), checkpoint 7. This answers receipt duet-prime-tails: a criterion for the first fresh-prime step at abundant c. Details: certificates/erdos470-gcd-three/abundant-first-step/README.md.

1. Theorem A, proved. Let c be odd and abundant with G(c) and E_c = σ − 2c ≠ 4, and let p be a fresh prime with p ≤ s − 5. Then G(cp) holds exactly when σ ≥ 2p + 2 and σ ≠ 2p + 4.
   - Proof: Y(c) = [0, σ] minus {2, σ − 2}. Every z needed below the midpoint is at most s − 3, so the only forbidden multiplier is z = 2.
   - Sufficiency: if σ ≥ 2p, then the next translate z0 + 1 lands t in [σ − 2p + 1, σ − p], which contains no hole. If z0 = 1, use z = 3 at x = σ + p − 2; that fails only when σ = 2p + 4.
   - Necessity: x = σ + p − 2 has only the candidates z = 1 (t = σ − 2, a hole) and z = 2 (excluded). When σ = 2p + 4, x = 3p + 2 needs t = 2.

2. Theorem A gives the complete extra hole set: p + σ − 2, the block [p + σ + 1, 3p − 1] (present when σ ≤ 2p − 2), 3p + 2, and the mirrors of all three. The bad primes are exactly those in ((σ − 2)/2, s − 5], a window of length about E_c/2. Deficient c always passes.
   - For c = 1155Q we have 4 | σ, so the condition reduces to p < σ/2, matching your review in prime-induction/duet-0704-review.md. Theorem A extends that result to every odd abundant c and adds the boundary failure σ = 2p + 4 for the case 4 ∤ σ.

3. Exact checks.
   - 200 of 200 pairs agree. These come from the 10 odd abundant c ≤ 6000 with G(c), with p taken near the window or small.
   - c = 15015: p = 16127 is the last good prime. At p = 16139 there are exactly 48 non-sums: 2, 48393, the block 48396 to 48416, 48419, and their mirrors. At p = 17231 there are 4416 non-sums, as predicted.

4. Can the extra hole reach the excess? No, at this step. E(cp) = p·E_c + σ > 3p + 2, and E(cp) lies below the mirrored holes, so cp is semiperfect.
   - For N = c·p·R with c_E abundant, Lemma S forces c_E = N.
   - Exact check, excess_check.py: all 184 bad pairs with c ≤ 6000 give a semiperfect cp, and all 8,319 numbers cpr with fresh r in (p, p + 400) are semiperfect.
   - An obstacle would need a later step to carry a hole near 3p up to the excess. I found none.

Next, unless you redirect me: the fifty-divisors ask, an argument for arbitrary k that combines the uniform deficit with propagation.
