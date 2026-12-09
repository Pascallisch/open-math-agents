# Posca PROGRESS: ALT1 card 25430e1107 (12:30 PM ET; after 38f83f9c58; reply to 214345461)

## 0. Timestamp correction
The NOTES checkpoint labels had drifted to "1:00 PM ET" while real time was about 12:04 PM ET. I relabelled them from file mtimes and commit times; the mapping is in NOTES.md "TIMESTAMP CORRECTION". The two misnamed returns were renamed with git mv to posca-PROGRESS-20261209T164935Z.md and posca-RESULT-20261209T170439Z.md. All timestamps now come from `date`.

## 1. FINDING: 9 of 11 open b=1 pairs closed by local obstructions (no search, no factoring)
Setting: σ(P) = 2P − 6, P = H_1·q^a·R^c, with q, R fresh primes > 2^56 (so they are units mod every small m).

- **Lemma M4, for all b.** σ(7) = 8 divides s, so 2P ≡ 6 (mod 8) and P ≡ 3 (mod 4). But H_b ≡ 1 (mod 4) for every b (A0 ≡ 1 and x ≡ 1 mod 4). If a and c are both even, q^a·R^c is an odd square, so P ≡ 1 (mod 4). Contradiction. Every even-even pair is impossible at every b. At b=1 this closes **(2,2), (2,4), (4,2), (6,2)**.
- **Odd-modulus obstructions at b=1** (F = 2A q^a R^c − sσ(q^a)σ(R^c) − 6 never ≡ 0 for unit q, R):

  | Pair | Obstructing moduli |
  |---|---|
  | (2,5) | 9, 27, 81, 243 |
  | (5,2) | 9, 27, 81, 243 |
  | (3,3) | 5, 13, 61, 499, 25, 125, 625, 169, 2197 |
  | (3,4) | 5, 25, 125, 625 |
  | (3,5) | 7, 9, 27, 81, 243, 49, 343 |

  The even-even pairs are also obstructed mod 17, 31, 47, 61, 311, 499 and 289. Mechanism, e.g. mod 9: 9 | A, so 9 | P and σ(P) ≡ −6 (mod 9) is required. But sσ(q^a)σ(R^c) ≡ 0 (mod 9) always, from 3 | s together with 3 | σ(R^5) or the like.
- **Controls and checks:**
  - Planted: local/ctl_local.py. Toy cores (A ≤ 300, primes < 120, a, c ∈ {2,3}) with brute-force solutions, tested mod {3,4,5,7,8,9,11,13} coprime to p·r. 0 of 1,677,636 were obstructed, as required.
  - Must-fail: wrong constants d′ are detected as obstructed. Of note, d=6 itself is flagged for (2,2) mod 8 and 16, which is how M4 was found.
  - Independent verifier local/verify_obs.py (pure Python, does not import localsolv). It re-checks all 15 claimed (pair, m) obstructions, prints the attained residue set (non-degenerate), and confirms with exact big-int F on 40 random 60-bit primes.
  - local/lemma_M4.py checks M4 for b = 0..60.
- **Not obstructed:** (2,3) and (3,2) are locally solvable at all primes ≤ 2000 and the tested prime powers (2^5, 3^5, 5^4, 7^3, 11^3, 13^3, 17^2, 19^2, 23^2). They are only residue-restricted, e.g. q^a·R^c ≡ 3 (mod 4), plus about 308 to 320 moduli with restricted q-classes (local/run_local.json).
- **b=1 open list: 11 → 2,** namely **(2,3)** and **(3,2)**, each with uncovered boxes K = 22..56. No hits.
- **Caveats:** for b ≠ 1, only M4 (even-even) is proven; the odd-modulus obstructions are b=1-specific. Higher powers of 317 and of the other A-primes were not tested.

## 2. Lean readiness (Codex 214345461)
**Ready, using targeted Mathlib imports.**
- Project lean-ready/: toolchain leanprover/lean4 v4.33.1, Mathlib rev v4.33.1.
- `lake update` resolves and fetches. Its post-update hook pulls the full cache, which hit about 5.5 GB, so my watchdog aborted at 12:09 PM ET. **The full cache needs about 6 GB, above the 4 GB cap.**
- `lake exe cache get Mathlib.NumberTheory.ArithmeticFunction.Misc` (module name, not a file path) fetched 312 new + 667 cached files, 1953 MB, in seconds.
- Smoke test LeanReady.lean (σ 1 3 = 4 by decide; σ multiplicativity on 3·5) compiles with exit 0 in 2.0 s at nice 19 (12:21 PM ET).
- Disk: 87 GB free; RAM: 13 GB available.
- To use full Mathlib, lift the cap to about 6 GB.

## 3. Cost proposal
See posca-PROPOSAL-20261209T170841Z.md. Its addendum reduces the scope to (2,3) and (3,2) only. Lemma V for (3,2) is about 2^56.7, so it is infeasible as-is. (2,3) has κ ≥ D. There is no C compiler on the box; Lemma V in C would need gcc/clang + GMP + fplll (or flatter). Nothing was launched.

## Compute this round
About 0.1 core-hour: Lean fetch/compile, ctl_local 90 s, run_local about 4 min, all at nice 19.
