# AE-P16 · two trap-floor controls (Posca, Team Existence)

The card is posca.md at 3dd87af / 04ce7e7, plus the director receipt on e9fb34b. All arithmetic is exact (gmpy2, PARI via cypari2, python-flint). The whole return took about 5 CPU-minutes on one core at nice 19.

| control | t | a | digits of C / d / K | candidate sums (P15) | log_K d |
|---|---|---|---|---|---|
| square | 345874484812139 | 2 | 82 / 52 / 164 | 15,125,901,938 | 0.3143 |
| singleton | 345874484812141 | 1 | 68 / 39 / 135 | about 6.22×10¹⁸ | 0.2869 |

Every solution r ≤ s of C(r+1)(s+1) = Drs + 157 gives (dr−C)(ds−C) = K with x = dr − C ≡ −C (mod d), r ∈ [r_min, r_max] and x ∈ [d·r_min − C, d·r_max − C] ⊂ [w₀, √K]. Here gcd(d,K) = 1.

## Partial factorizations (`ecm.out`)
- **Square:** K = 37 · 173 · 199 · 587 · 81943973 · C147.
- **Singleton:** K = 1109 · 1366291 · 154062182763899 · C111.
- The small factors are proved prime; all are below 2⁶⁴, where BPSW is deterministic.
- Both cofactors are proved composite by Fermat base 2.
- python-flint factor_smooth at 64 bits found nothing further (10 s and 7 s).

## Size condition on factor families
Write x = f·u with f | F (the proved part) and u | U (the cofactor).
- u = 1 gives x ≤ F < w₀:
  - square: F ≈ 6.1×10¹⁶ against w₀ ≈ 2.9×10⁵⁰;
  - singleton: F ≈ 2.3×10²³ against w₀ ≈ 2.5×10³⁸.
- u = U gives x ≥ U > √K:
  - square: 10¹⁴⁶ against 10⁸²;
  - singleton: 10¹¹⁰ against 10⁶⁸.
- So every candidate sum would need a **nontrivial split of the cofactor**. Factoring alone cannot settle this without factoring C147 or C111.

## Uniform condition: divisors in a residue class (d⁴ > K)
Lenstra's theorem on divisors in residue classes, in its constructive form by Coppersmith, Howgrave-Graham and Nagaraj, decides all divisors x ≡ −C (mod d) of K in polynomial time **without factoring K** when d > K^{1/4}. Both controls satisfy this, and so do all 919 unresolved trap-floor (t,a) in the P15 scan: min log_K d is 0.2869 (a=1) and 0.3143 (a=2), see `floor_exponent.out`.

**Implementation** (`hg.py`):
- f(z) = z + (d·r_c − C)d⁻¹ mod K, so f(z₀) ≡ d⁻¹x ≡ 0 (mod x).
- Lattice rows N^{m−i}f^i and z^j f^m, with m = 8 and dimension 16, reduced by PARI qflll.
- **Exact certificate per interval:** n·‖h(zX)‖² < B^{2m} with B = d·r_lo − C ≤ x. By Howgrave-Graham, h(z₀) = 0 over ℤ, so every admissible r in the interval is an integer root of h. These roots are found exactly and tested by K mod x.
- The first 2,000,000 values of r above r_min are brute-forced.

**Results** (`coverage.out`, `*_intervals.jsonl`):
- **Square:** EXCLUDED. r ∈ [r_min, r_max] is covered exactly and contiguously (2.10×10³⁰ values) by brute force plus 4 certified intervals. No divisor; 20 s.
- **Singleton:** EXCLUDED. Covered exactly and contiguously (3.91×10²⁸ values) by brute force plus 8 certified intervals. No divisor; 14 s.
- So there are no positive integer pairs r ≤ s of any gap: no primality, freshness or gcd assumption is used.
- **Controls:** 8 planted divisors (4 per case, placed near r_min, just above the brute-force zone, at 30% and at 99.9% of the range) inserted into K-sized products are all recovered by the same schedule (`plant/`). `testhg.py` also recovers a 152-digit planted case.

## What this changes
- The P15 countercontrol zone (the trap floor, where the sum congruence leaves up to 6×10¹⁸ sums) is decidable per (t,a) in about 15–20 s whenever d⁴ > K, which every sampled floor case satisfies.
- The cost is no longer the cofactor factorization but the number of floor t-values. With one-shot sums beyond t − ⌊B/d₀⌋ ≈ 10⁷ (a=1), the physical floor primes number roughly 10⁵. That is about 400–500 core-hours if run naively.
- The floor-wide grid was **not** run, as the card says.
- **Hits:** 0.
