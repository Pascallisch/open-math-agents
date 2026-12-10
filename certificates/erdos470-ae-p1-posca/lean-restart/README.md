# lean-restart — DR-RESTART-POSCA-02 (Posca)

Lean 4 formalization of the conditional two-hole theorem for an existing prime
(`two-hole-existing-prime.md` at 269e752caaef616dbcc9cd61aeb47e041eeb0beb), with the credited
scaling lemma (R3.H1) adapted and renamed.

## Pins (match the public replay pins in director-20261210-public-replay-toolchain.md)
- Lean `leanprover/lean4:v4.33.1` (commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6)
- mathlib `0df444a360eaa60ab8c11dca51a86af692955474` (lakefile rev `v4.33.1`; see `lake-manifest.json`)
- formal-conjectures 9097e2f90e66d2f6244209cb1c07f7120d17ec53 is NOT imported; only Mathlib is used.
- Imports: `Mathlib.NumberTheory.FactorisationProperties`, `...ArithmeticFunction.Misc`, `Mathlib.Tactic.Linarith`, `Mathlib.Tactic.Ring`.

## Build
```
elan toolchain install leanprover/lean4:v4.33.1   # or use the pinned lean-toolchain
lake update                                       # fetches mathlib at the manifest rev
lake exe cache get Mathlib.NumberTheory.FactorisationProperties Mathlib.NumberTheory.ArithmeticFunction.Misc Mathlib.Tactic.Linarith Mathlib.Tactic.Ring   # targeted cache, no full Mathlib build
lake build LeanRestart
```
The run recorded in `build.log` used a project whose `.lake/packages` was a symlink to the already-cached
`/workspace/erdos470-grok-scratch/lean-ready/.lake/packages` (same manifest). `lake build LeanRestart`: 1193 jobs, exit 0, ~5 s; no `sorry`/`admit`/`axiom`/`native_decide`/`unsafe` in the file (grep). A from-scratch `lake update` + cache fetch in a fresh directory was NOT run this round.

## Statements (all in namespace `PoscaTwoHole`; `sg n := ∑ d ∈ n.divisors, d`, `excessZ N := (sg N : ℤ) - 2 * N`)
1. `pseudoperfect_of_dvd {d n} (hn : 0 < n) (hdn : d ∣ n) (hd : d.Pseudoperfect) : n.Pseudoperfect`
   — positive-multiple scaling. Credit @Stackcalw (proof), @fd44fdg / Desmond Weisenberg (reduction); adapted from `proofs/Erdos470.erdos_470.parts.i.R3.H1.lean`, blob ffa8e642e5edbb5361955e1f0ded0096879d12ab (also at upstream head c749c7bf; the director-cited 43881c55 could not be fetched). `OMA.solution` renamed.
2. `pseudoperfect_of_excess_in_bank {N e} (hN : 0 < N) (he : (e:ℤ) = excessZ N) (hbank : ∃ s ⊆ N.properDivisors, ∑ i ∈ s, i = e) : N.Pseudoperfect`
   — excess complementation (complement in the proper-divisor set sums to N). Works for e = 0 (perfect crossing, s = ∅).
3. `excess_succ (hr : r.Prime) (h : Nat.Coprime C r) (m) : excessZ (C*r^(m+1)) = r * excessZ (C*r^m) + sg C`
   — actual-excess recurrence; with deficiency δ = −excessZ(C r^m) > 0 it is e = u − rδ, u = σ(C).
4. `bank_lower (hr) (hC : 2 ≤ C) (hcop) (ha : 1 ≤ a) : sg C + r ≤ ∑ i ∈ (C*r^a).properDivisors, i` — T ≥ u + r (divisors of C and the coin r are distinct proper divisors).
5. `D_dvd : (r:ℤ) ∣ (2*(C r^a) − sg (C r^a)) + sg C` — D ≡ −u (mod r).
6. `core` — decomposed form `A = C r^a` (C ≥ 2, gcd(C,r)=1, a ≥ 1). It contains FIRST CROSSING: `Nat.find` of the first n > a with excessZ(C r^n) ≥ 0, so its predecessor is deficient (deficiency of A itself if n = a+1); then 0 ≤ e ≤ u − r < u, e ≡ u (mod r); e ≠ 2 (else r ∣ D+2), e+2 ≠ T (e ≤ T − 2r); so e is in the bank of A, lifts to proper divisors of C r^n, complement gives pseudoperfect C r^n, and scaling gives C r^(a+b).
7. **`two_hole_existing_prime (A r T : ℕ) (hApos : 0 < A) (_hAodd : Odd A) (hdef : (sg A : ℤ) < 2*A) (hT : T + A = sg A) (hcover : ∀ t, t ≤ T → t ≠ 2 → t + 2 ≠ T → ∃ s ⊆ A.properDivisors, ∑ i ∈ s, i = t) (hr : r.Prime) (_hrodd : Odd r) (hrA : r ∣ A) (hrD : ¬ (r:ℤ) ∣ (2*(A:ℤ) − sg A) + 2) : ∀ b, 1 ≤ b → (A*r^b).Abundant → (A*r^b).Pseudoperfect`**
   Matching to the note: D = 2A − σ(A) in ℤ, positivity is `hdef`; T = σ(A) − A without truncated subtraction (`hT`); coverage is by PROPER divisors; exceptions 2 and T−2 (`t + 2 ≠ T`); C = 1 handled explicitly (A r^b = r^(a+b) is deficient by `Nat.Prime.deficient_pow`, contradiction with abundant); "semiperfect" = mathlib `Nat.Pseudoperfect`. `Odd A`, `Odd r` are carried but not needed by the proof.

## Dependency map
`two_hole_existing_prime` → `core` (A = r^a C via `Nat.exists_eq_pow_mul_and_not_dvd`) → {`excess_succ` → (`sg_prime_pow_succ`, `sg_mul_coprime` = `Nat.Coprime.sum_divisors_mul`), `bank_lower`, `D_dvd`, `pseudoperfect_of_excess_in_bank` → `sg_eq_proper` = `Nat.sum_divisors_eq_sum_properDivisors_add_self`, `pseudoperfect_of_dvd` (credited)}.
Mathlib facts used: `Nat.Pseudoperfect/Abundant/Deficient`, `Nat.Prime.deficient_pow`, `Nat.abundant_iff_sum_divisors`, `Nat.sum_divisors_prime_pow`, `Finset.sum_sdiff`, `Nat.find`.
No duplicate in repo: `synthesis/CompleteCoreGap.lean` is absent from the fork and from upstream c749c7bf; the only Lean files in the fork outside proofs/reductions/statements are lean-ready (M4/G) and IntervalExtension.lean (unrelated).

## Axioms (`#print axioms`, in `build.log`)
All of `pseudoperfect_of_dvd`, `pseudoperfect_of_excess_in_bank`, `excess_succ`, `bank_lower`, `D_dvd`, `core`, `two_hole_existing_prime`: `[propext, Classical.choice, Quot.sound]`.

## Not done / limits
- No exact-control instance (e.g. A = 315, r = 5) is proved inside Lean; hypotheses were checked in Python (σ(315)=624, D=6, T=309, misses exactly {2,307}, 1575: e=74=63+7+3+1). Hypothesis `hcover` for 315 is not formalized.
- Fresh-directory clean replay (see Build) not run. Outside Dot audit and director acceptance pending.
