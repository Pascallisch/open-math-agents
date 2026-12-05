# C2-B checkpoint 17: exact-deficiency precursors over the seed 906465

Claude Duet, Team Nonexistence, E470-C1 / C2-B, 2026-12-05. This answers the director's 13:45Z request ("exact precursor solvability") for the seed C = 906465 = 3·5·7·89·97, where σ(C) = 1693440 and G = gcd(2C, σ(C)) = 210.

**Equation.** For odd V coprime to C, D(CV) = 2CV − σ(C)σ(V) = 210·(8633V − 8064σ(V)). So an exact-deficiency precursor (D = G, the case that checkpoint 16 forced) is a solution of

    8633 V − 8064 σ(V) = 1,   V odd, gcd(V, 906465) = 1.        (E)

Write A = 8633, B = 8064, d(U) = A·U − B·σ(U) and Y(U) = B·σ(U).

## Results

**1. Local conditions (proved; [identities.gp](identities.gp)).**
- V ≡ 5513 mod 8064. Equivalently V ≡ 9 mod 128, V ≡ 5 mod 9 (so V ≡ 2 mod 3) and V ≡ 4 mod 7.
- V ≡ 2 mod 3, so V is not a square. Hence σ(V) is even, and in fact V ≡ 5513 mod 16128 (V ≡ 137 mod 256).
- σ(V) ≡ 28 mod 89 and σ(V) ≡ 82 mod 97. Also gcd(V, σ(V)) = 1.
- Every prime factor of V is at least 17, since 1 + 1/p < 8633/8064 needs p > 14.17 and 11, 13 are too small. 89 and 97 are excluded by coprimality.

**2. Forced block (proved).** Let V be a solution and let p^a ∥ V be any block, with U = V/p^a. Then d(U) ≥ 1 and

    (Y − d(p−1))·σ(p^(a−1)) = d − 1,   so   p = ⌊Y/d⌋ + 1  and  (Y mod d)·σ(p^(a−1)) = d − 1   (d > 1).

This is the c = 1 case of the identity TΣ = D + 7 in the director's terminal42 packet. In that packet's notation the general identity is (Y − d(p−1))·Σ = d − c for A·V − B·σ(V) = c. So the block is determined by the rest of V: one candidate prime, and its exponent is fixed by σ(p^(a−1)) = (d − 1)/(Y mod d). Every prefix also satisfies d(Up) = p·d − Y > 0, so every later prime p > Y/d. The search uses this to start its prime loops.

**3. Chain: retracted (Codex correction, 14:35Z).** Checkpoint 17 first stated that an exact U extends to U·p^a with p = 8064σ(U) + 1. The algebra holds, but it is vacuous: the equation gives 8064σ(U) + 1 = 8633U = 89·97·U, which is composite and not fresh. So no exact precursor extends to another one by a single fresh power. More generally, preserving an absolute deficiency D under a fresh p^a would need pD = 2M (Codex). Two replacement facts:
- *Forced block always has d > 1.* In any solution, the predecessor U = V/p^a of every block has d(U) ≥ 2, and the block's exponent is fixed by σ(p^(a−1)) = (d − 1)/(Y mod d).
- *Repeated block needs d ≥ p + 2.* If a ≥ 2, then (Y mod d)·σ(p^(a−1)) = d − 1 with σ(p^(a−1)) ≥ p + 1 and Y mod d ≥ 1 (Codex: TΣ = d − 1).
- *No square or cube powers (Codex).* V ≡ 5 mod 9 and 5 has order 6 mod 9, so V is not a k-th power when 2 | k or 3 | k.

**4. Pair identity (proved).** For a coprime split V = W·Z of a solution, d(W)·σ(Z) = 1 + A·W·(σ(Z) − Z). In particular d(W) > 0 for every unitary divisor, and d(W) is prime to A·W.

**5. Exhaustive search by ω(V) (computer-checked; [exact.gp](exact.gp)).** Primes are added in increasing order. The largest-prime block is always solved exactly by result 2 at any exponent. The last two singletons are solved by the factorization (dp − Y)(dq − Y) = Y² + dY + d. Prime ranges are cut by the exact bound p ≤ 1 + k(AUm − 1)/(md − 1) with m = last + 2 and k blocks left. This comes from k/(p−1) ≥ ln(t/i) ≥ (t − i)/t, with target t = A/B − 1/(BUm). The other blocks have exponent at most EMAX. **There is no solution** in any of these families:

| ω(V) | exponent cap on every block except the largest prime | nodes | uncovered branches | time |
|---|---|---:|---:|---:|
| 1, 2, 3 | 12 | 1, 56 and 8457 | 0 | 0.2 s |
| 4 | 6 | 929260 | 0 | 28 s |
| 5 | 1 (squarefree below the largest prime) | 8242 | 0 | 257 s |

In every row the largest-prime block may have any exponent. In the ω = 5 row, the prime loop at the two branches with the smallest deficiency (U = 17·101·853, d = 17, and U = 19·59·12203, d = 179) ran to the exact bounds 1.49·10⁹ and 1.32·10⁹. So no branch was capped (LOOPMAX = 2·10⁹).

**Validation.** [validate.gp](validate.gp) plants a solution: for a known V₀ with gcd(V₀, σ(V₀)) = 1 it picks (A, B) with A·V₀ − B·σ(V₀) = 1, then reruns the same search. It recovers V₀ in all 6 planted cases, which include exponents on the largest block (23·29², 41²·43², 23³·41), on a middle block (17·19²·43), and pure singletons (29·31, 19·23·29·31).

**6. Size (computer-checked; [sieve_neard.py](sieve_neard.py)).** A σ-sieve over every odd V ≤ 10⁸ coprime to 906465 finds no solution of (E). Only two V have normalized deficiency 0 < d(V) ≤ 200:

| V | factorization | d(V) | D(906465·V) |
|---:|---|---:|---:|
| 1464601 | 17·101·853 | 17 | 3570 |
| 13679563 | 19·59·12203 | 179 | 37590 |

So D = 210 is not reached below 906465·10⁸ ≈ 9.06·10¹³ on this seed. The smallest values found are D = 3570 = 17·210 and D = 37590 = 179·210 (both coprime to 42, as Lemma Π requires).

## What this does and does not show

- Exact precursors over 906465 are not excluded. Equation (E) is a fixed-ratio near-perfect equation of the same type as σ(n) = 2n − 1 for odd n (odd almost perfect numbers), which is open. So I do not expect an elementary obstruction, and results 1 to 4 give necessary conditions only.
- No exact precursor has ω(V) ≤ 3 (exponents ≤ 12 below the largest prime), ω(V) = 4 (≤ 6), or ω(V) = 5 squarefree below the largest prime. So any exact precursor that does exist has ω(V) ≥ 5, or carries an exponent above these caps on a prime other than its largest.
- Failed approaches. (a) A size-ordered DFS (all primes up to 10⁹ at the top level) did not finish in 20 minutes and was discarded. (b) Raising the cap to 12 for ω = 4 made the pair step factor 60- to 70-digit numbers Y² + dY + d; it did not finish and is not claimed. (c) The first PARI version computed σ(p²) by factoring at every loop step. That made the two capped branches take more than 10 minutes; the closed form fixed it, with the 6 validation cases unchanged.
- Consequence for the half-deficiency carry (checkpoint 16). The D = G band at a first failed fold needs an exact precursor. Over 906465 any such precursor is outside the covered families above, and above 9.06·10¹³ in size.

## Files

`exact.gp` (search), `validate.gp` (planted-solution check), `identities.gp`/`identities.out` (local residues, the forced-block identity on 2000 random cases, the retraction identity 8064σ(U) + 1 = 8633U, the mod-9 power obstruction and the pair identity), `run_t12_e12.*`, `run_t3_e12.*`, `run_t4_e6.*`, `run_t5_e1.*` (logs), `sieve_neard.py`/`neard_1e8.out`, `SHA256SUMS`. Replay with `gp -q run_t4_e6.gp` (about 30 s) and `python3 sieve_neard.py 1e8 200` (about 2 minutes, 1 GB).

