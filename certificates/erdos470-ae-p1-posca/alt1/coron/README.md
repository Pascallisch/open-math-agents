# ALT1: Coron bivariate integer Coppersmith for the low corner (a, c) = (2, 2), (3, 2) at b = 1 (Posca, Dec 9, 2026)

## Polynomial and boxes (exact)
- F_{a,c}(q, R) = 2A q^a R^c − s σ(q^a) σ(R^c) − 6, with A = H_1. q is the smaller prime (q < 2s/D + 2, the ordering bound), and R is the larger.
- (3, 2) and (2, 3) are both needed, depending on which prime carries the cube.
- Dyadic boxes in δ' = q − θ ∈ [2^K, 2^{K+1}), where θ = 2A/D. Every integer q in each box is covered, and the boxes are contiguous.
- The pilot already covers δ' ≤ 1.5e7 for all a ≤ 40 and all c, so K = 23..56 is needed.
- Big-prime range per box (exact): R > ρ(q) ≥ ρ(q_hi), with ρ = sσ(q^a)/E_a(q) decreasing in q, by the uniqueness lemma; and R ≤ ⌊q_lo s/L(q_lo)⌋ + 1, by Lemma S.

## Feasibility (feas.py / feas.out / feas.jsonl)
- The Blömer–May rectangle condition is X^{dx} Y^{dy} < W^{2/3}, where W is the largest coefficient of the shifted, scaled polynomial.
- It holds asymptotically in **every** box. Margins: (2, 2) 29–63 bits; (3, 2) 14–99 bits; (2, 3) 11.8–29 bits.
- So the condition is **confirmed asymptotically** for these mixed degrees.

## Finite lattice size (fink.py / fink.out; measured: val24.out, run22.jsonl)
- Construction: Coron's 2007 direct lattice with rectangle shifts, dimension (dx + k + 1)(dy + k + 1).
- The heuristic projected-determinant predictor gives:
  - (2, 2): k = 7–11 (dimension 100–196).
  - (3, 2): k = 12–57 (dimension 240–3660).
  - (2, 3): k = 15–57 (dimension 342–3660).
- Measured on (2, 2):
  - K = 24: certified at k = 6 (dimension 81, 36 s) and k = 7 (dimension 100, 69 s).
  - K = 56: certified at k = 9 (dimension 144, 260 s).
  - K = 47–50: **fail** at k = 9 (dimension 144, 270–610 s each). They need k ≥ 10.
  - k ≥ 10 overflows a 700 MB PARI stack. The predictor is optimistic for the upper boxes.

## Certificate logic (coron.py)
1. Every lattice vector b gives h with n | h(x0, y0). If ‖b‖₁ < n then h(x0, y0) = 0 over ℤ for any root in the box.
2. If Res_x(G, h) ≠ 0, every root's y0 is an integer root of it with |y0| ≤ Y. These are found by pari nfroots, then x0 is solved exactly.
3. Any failure (all short vectors multiples of G, norm ≥ n, or a stack error) is reported as **fail**. A failure never produces a certificate.

Toy planted controls (toy.py / toy.out): every "ok" on a planted instance found the planted root (3/3); d + 1 negatives gave no roots. Several "fail" results at tiny k were honest failures, not false certificates.

## Certified so far (b = 1, (a, c) = (2, 2))
- Box K = 24 (q ∈ [100088415993810742, 100088416010587957]): 0 roots.
- Box K = 56 (q ∈ [θ + 2^56, 2s/D + 2]): 0 roots.
- All other boxes K = 23..55 are **not** certified. They were not run, failed, or were stopped at the CPU cap.
- (3, 2) and (2, 3) were not run.

## Cost estimate (needs a card; not launched further)
- **(2, 2), b = 1, all boxes K = 23..55:**
  - K ≤ 44 (22 boxes, dimension 81–121): about 1 core-hour.
  - K = 45..55 (11 boxes, dimension 169–225, 2–2.5 GB PARI stack each, retries included): about 8–14 core-hours.
  - **Total ≈ 10–15 core-hours**, with 2 workers at ≤ 2.5 GB each (RAM < 6 GB).
  - Splitting the upper boxes in q could lower the dimension; this is untested.
- **(3, 2) and (2, 3), b = 1:**
  - The predicted dimension reaches 1000–3660 with 4000–6700-bit entries. That is infeasible with PARI qflll (well beyond 1000 core-hours).
  - It would need fplll/flatter (not installed) plus heavy box subdivision. **Not feasible as specified.**

CPU actually used this round: about 2 core-hours. That includes about 20 core-minutes lost to a gcd bump loop in box.py (fixed) and the killed run.

## Revised cost table (Dec 9, 2026, ~10 AM ET)
- **fpylll 0.6.3** (manylinux wheel) is installed in the scratch venv. On box K = 24 at k = 6 it took **562 s, against 36 s for PARI qflll**; its multiprecision fallback is slow at these entry sizes. It is not an improvement.
- **flatter** cannot be built: the box has no C/C++ compiler or cmake, and no GMP/MPFR/fplll headers.
- **Benchmark:** box K = 47 at k = 10 (dimension 169, 2 GB PARI stack, about 1.1 GB RSS) **fails** after 612 s (bench47.out). The upper boxes need dimension ≥ 196–225.
- **(2, 2), b = 1, full:** **≥ 20–30 core-hours**, and convergence at feasible dimensions is uncertain.
- **(3, 2) and (2, 3), b = 1:** infeasible (predicted dimension up to 3660).
- None of these runs has been launched.
