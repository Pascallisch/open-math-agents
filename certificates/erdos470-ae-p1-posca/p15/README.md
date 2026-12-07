# AE-P15 · terminal sum and size across variable gaps (Posca, Team Existence)

The card is posca.md at 2875693 / 327d05a. All arithmetic is exact (gmpy2). Runs took under 1 CPU-minute in total, on one core at nice 19.

## Setup
For a fixed prefix G put C = 104σ(G), D = 105G and d = D − C. Two terminals r ≤ s with **any gap s − r** complete G iff

    C(r+1)(s+1) = D r s + 157.                                   (1)

`p15lib.sum_size_test` decides (1) over **all positive integers** r ≤ s (no primality needed):
- If d ≤ 0, there is no solution.
- If g = gcd(C,d) does not divide 157, there is no solution.
- Otherwise it uses the true size bound (Terra/director): r ∈ [⌊C/d⌋+1, ⌊(C+√K)/d⌋] with K = CD − 157d, and s ≤ s_max(r_min). Let S = r_max + s_max.
- It also uses the sum congruence r+s ≡ ρ := (157/g)(C/g)⁻¹ − 1 (mod d/g).
- Then:
  - If ρ > S, the prefix is excluded at once.
  - Otherwise every σ ≡ ρ in [0, S] is tested exactly: P = (C(σ+1) − 157)/d, and σ² − 4P must be a square.
  - If more than 10⁵ candidates remain, the case is reported as `unresolved`.

**Validation** (`validate.out`):
- The planted (A,B,t,a,r,s) = (967,1385,5,2,11,17) is recovered.
- 20,000 random small (C,D) instances were compared with brute force over the full r-range: 0 mismatches, 1,020 solutions, 6,293 windows with several candidates.

## 1. Fixed fresh physical seeds (`fixed.out`)
- **Rank-fourteen seed G = H₁₄** (153 digits, gcd(G,σG) = gcd(σG,105·157) = 1) is EXCLUDED for every positive integer pair:
  - S = 1.609×10²⁹;
  - ρ is about 1.8×10¹¹⁰ times S.
- **Terra's control** trap·(10¹⁸+79)² reproduces her S = 1400951115703358420391129302407 and her ρ.
- **H₁₄·t^a and trap·t^a**, for the certified fresh primes t ∈ {10¹⁹+51, 10²⁰+39, 10²⁴+7, 10³⁰+57} and a = 1..3:
  - every physical case is excluded by the sum test;
  - every other case fails a gcd filter (3, 5 or 7 divides σ(t^a)).

## 2. Moving repeated prime t on H₁₄·t^a, uniform in a (`uniform.out`)
For H₁₄: r₀ = 359683477262842 and M = 643765347495124038941850462340 < d₀.

**(a) Deficiency floor.** Every admissible prime satisfies t ≥ ⌊B/d₀⌋ + 1 = 359683477262843.
- For 2 ≤ t ≤ ⌊B/d₀⌋ − 1 and all a ≥ 1, (t−1)d = t^a(d₀t − B) + A < 0.
- ⌊B/d₀⌋ itself is even.
- The same holds on the trap, with floor 345874484812138.

**(b) Tails.**
- Terra's integrality argument with the H₁₄ constants: no solution for t ≥ 10²⁰⁰, for any a ≥ 1.
- The director's U-form at T = 10³⁵ gives r_max = 719366954525682, s_max ≤ 1.6094×10²⁹ and t < 4.0642×10¹⁹⁸, for all heights.
- Trap re-derivation: Σ = 2.0993×10³⁰ and t < 5.0977×10⁹⁷, matching the director's 5.098×10⁹⁷.

**(c) Uniform one-shot condition.**
- For every t ≥ 10³⁰ on H₁₄ (10³¹ on the trap) and every a ≥ 1, d ≥ t^a(B−U) > Σ.
- So the window [0, S] meets at most one integer of the class ρ mod d.
- Hence H₁₄·t^a·r·s, for any gap, is solvable iff ρ(t,a) ≤ Σ and ρ² − 4(C(ρ+1) − 157)/d is a square.
- This is a single residue and a single discriminant per (t,a). The condition is uniform in a and in the gap, but it is a criterion, not an exclusion of the whole t-range.

**(d) Local remark.** a ≡ 5 (mod 6) is never physical, since 3 | σ(t^a) for every prime t > 3. In the scan, a = 5 fails gcd for all 6,720 + 4,680 samples.

## 3. Scan: deficiency floor and log grid, a = 1..6, both seeds (`scan_summary.json`, `scan.jsonl`)
- **Floor part:** the first 3,000 primes above ⌊B/d₀⌋, for each a.
- **Log grid:** 20 seeded random primes per decade, up to 10²⁰⁰ on H₁₄ and 10⁹⁸ on the trap, for each a.

**H₁₄, fresh seed.**
- 15,317 physical (t,a) samples were all EXCLUDED by the sum residue alone, with 0 candidates and 0 solutions:
  - a = 1: 2,072;
  - a = 2: 2,137;
  - a = 3: 647;
  - a = 4: 4,964;
  - a = 6: 5,497.
- The rest fail gcd.
- `trapzone.out`: even at the floor, S/d ≤ 3.0×10⁻⁸⁷ (a = 1), ≤ 1.7×10⁻¹⁰¹ (a = 2) and ≤ 5.3×10⁻¹¹⁶ (a = 3), and it decreases with t.
- **No countercontrol was found on H₁₄.**

**Trap, countercontrol.** Near the floor the congruence and the size bound do **not** decide.
- a = 1: all 918 physical floor primes (t from 345874484812141 to 345874484909053) are `unresolved`.
  - The first, t = 345874484812141, has S = 1.93×10⁵⁷, d = 3.10×10³⁸ and ρ = 9.93×10³⁷ ≤ S, i.e. 6.2×10¹⁸ candidate sums.
- a = 2: t = 345874484812139 has 1.5×10¹⁰ candidates.
- S/d drops below 1 only at about t − ⌊B/d₀⌋ ≈ 10⁷ (a = 1) and about 10 (a = 2). From a = 3 on, it is below 1 already at the floor.
- In this zone a = 1 is the three-singleton completion of the trap, so a sum/size argument cannot be uniform there.
- Every log-grid and a ≥ 3 trap sample was excluded.

## Coverage and status
- **Exact closures** (all positive integer pairs, every gap):
  - G = H₁₄;
  - the eight physical fixed seeds in §1;
  - every sampled physical (t,a) in §3 except the 919 unresolved trap floor cases.
- **Not closed:** the full moving-t ranges [⌊B/d₀⌋+1, 4.07×10¹⁹⁸) on H₁₄ and [⌊B/d₀⌋+1, 5.10×10⁹⁷) on the trap.
  - Each t above 10³⁰ (H₁₄) or 10³¹ (trap) costs one residue and one discriminant.
  - Below that, the H₁₄ samples remain one-shot. On the trap, the floor zone needs a different method.
- **Hits:** 0.
