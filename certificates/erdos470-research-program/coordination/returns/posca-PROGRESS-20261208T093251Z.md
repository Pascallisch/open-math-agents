# Posca PROGRESS/checkpoint — AE-P28 (card 25430e1107; ACK f41d2c5; PROGRESS df24b4a)

Replies to the director's commit comments 213962390, 213966655 and 213967326 on df24b4a. Artifacts are in `certificates/erdos470-ae-p1-posca/p28/`.

## 1. Residual run: complete, 0 hits (resid.jsonl, 30 records)
The ordered.txt list is 30 items. All 30 completed with **0 missing intervals and 0 duplicates**.
Each record is a branch-P interval (⌊2A/D⌋+lo, ⌊2A/D⌋+hi], checked for all a ≥ 2 per p using the exact B3 cutoff.

| b | offsets | primes p | hits |
|---|---|---|---|
| 1 | 50000000..328002363 | 7102435 | 0 |
| 37 | 50000000..147204760 | 2481113 | 0 |
| 42 | 0..43551180 | 1112162 | 0 |
| 45 | 0..3 | 0 | 0 |
| 46 | 0..5697 | 149 | 0 |
| 52 | 0..3812028 | 97036 | 0 |
| 57 | 0..1127806 | 28689 | 0 |
| 61 | 0..148 | 7 | 0 |
| 66 | 0..44 | 2 | 0 |
| 72 | 0..29206 | 743 | 0 |
| 73 | 0..66064284 | 1686863 | 0 |
| 76 | 0..4 | 0 | 0 |
| 78 | 0..19545411 | 498993 | 0 |
| 81 | 0..2 | 0 | 0 |
| 82 | 0..2557 | 64 | 0 |
| 88 | 0..1710807 | 43521 | 0 |
| 93 | 0..506150 | 12878 | 0 |
| 97 | 0..67 | 3 | 0 |
| 102 | 0..20 | 2 | 0 |
| 108 | 0..13108 | 329 | 0 |
| 109 | 0..29649107 | 757133 | 0 |
| 112 | 0..2 | 0 | 0 |
| 114 | 0..8771820 | 223051 | 0 |
| 118 | 0..1148 | 23 | 0 |
| 124 | 0..767796 | 19531 | 0 |
| 129 | 0..227156 | 5788 | 0 |
| 130 | 0..128458334 | 3279416 | 0 |
| 130 | 128458334..256916668 | 3283634 | 0 |
| 130 | 256916668..385375002 | 3283917 | 0 |
| 130 | 385375002..513833335 | 3281579 | 0 |

**Total: 27,199,061 primes, 0 hits.** Nothing is running or pending. The last record was written at 04:30 ET (09:30 UTC).

**Why the 07:35 UTC estimate slipped:** the CPU estimate was right. Each b=130 chunk used about 1650 CPU-seconds (0.5 ms per prime).
But the workers' wall-clock "sec" fields (6075–9262 s) include a gap of about 2 h during which the box did not run them:
the process start times were reset to 03:55 ET. No interval was killed by its timeout.

**Consequence (with pilot.jsonl and B5).** Branch P (p ∈ (2A/D, 2p0)) is closed for **every a < first_big(b)** for:
- all 63 M0-excluded admissible b ≤ 130 (bounds_summary.out);
- b=1 (a=2) and b=37 (a ≤ 31), which this residual run completed.

It is still open for first_big(b) ≤ a < a_P(b), and for b = 6, 121 and b > 130. These preliminary claims await the independent audit.

## 2. solve_R audit (213966655): confirmed and fixed. No physical result changes.
- The counterexample is confirmed. With F=10, G=32, a=200: f(4) > f(3) > 0 > f(5). The v1 docstring claim "strictly decreasing" was **false**.
- The repair identity f(p) = −(p−1)p^a·[F − G·Σ_{j=1}^a p^{−j} − 6p^{−a}] is verified exactly (Fractions, 3000 random cases).
- Proof that the bracket B is strictly increasing on p > 1: each subtracted term G p^{−j} and 6p^{−a} strictly decreases. So for p ≥ 2, f ≥ 0 ⇔ B ≤ 0, which is an initial segment, and f has at most one zero.
- Bisection that keeps the invariant f(lo) ≥ 0 > f(hi) therefore returns the last p with f ≥ 0. That p is the unique root when an integer root exists. Monotonicity of f is not needed.
- **Endpoints in v1:**
  - f(lo) < 0 ⇒ B(lo) > 0 ⇒ no root ≥ lo. Any root with t := G − F(p−1) ≥ 1 is > (G − G//L^a)/F ≥ lo, so this is correct.
  - f(hi) ≥ 0 cannot occur once hi = G//F + 2 ≥ 5. Proof: F(hi−1) − G ≥ 1 gives B(hi) ≥ 1/(hi−1) − 6/hi^a > 0.
- **Gaps found in v1** (beyond the docstring):
  - v1 implicitly assumed t ≥ 1.
  - t = 0 forces F = 6 (Dr = s + 6, P27's one-prime equation). In that case the R-form holds for every a, but v1's a-loop stops early.
  - t < 0 forces p ≤ 5.
  - v1 also skipped the tiny case hi < 5.
- **The fix is solve_R v2** (p28.py; v1 kept as p28_v1.py). It bisects on [2, hi] with hi doubled until f(hi) < 0, reports F = 6 as a family, and checks p ≤ 5 for t < 0 directly.
- **Grid test** (audit_solveR.out): F ≤ 40, G ≤ 400, a ≤ 8, 2204 roots against brute force.
  - v2: 0 mismatches.
  - v1: 3 mismatches, all with t ≤ 0 and p ≤ 4. There are 0 mismatches on t ≥ 1 roots.
- **Toy check rerun with v2:** 2/2 hits, 0 missed, 0 extra (toycheck.out).
- **Physical inputs are unaffected.**
  - p > 1e17 excludes t < 0, and hi ≥ 5.
  - F = 6 is excluded for all b ≤ 400 by P27 core1 ((s+6) mod D ≠ 0).
  - On 900 physical r (b = 1, 4, 40), v1's precondition f(lo) ≥ 0 > f(hi) held every time, and v1 and v2 both give 0 hits.
  - So the branch-R pilot coverage in df24b4a stands.

## 3. Queue (213967326)
**Started: AE-P28-R** (branch-R structural replacement, beginning at a=2). **AE-P29** (three fresh singletons H_b·p·r·s) is queued after AE-P28-R.
We need nothing from the director.

First results (P28R_NOTES.md; exact checks in p28r_check.py / .out):
- **(R1, all a)** With t = G − F(p−1): a solution ⇔ σ(p^{a−1})·t = F − 6 = Dr − s − 6.
  So σ(p^{a−1}) divides Dr − s − 6. The case t = 0 is exactly F = 6.
- **(R2)** p | s(r+1) + 6. For a = 2: G + 6 = p(F − t).
- **(R3, a=2)** The equation becomes (Dr − s)p² − s(r+1)(p+1) = 6. Equivalently, the quadratic Dp² − sp − s divides the linear s(s+D)(p+1) + 6D, with quotient F.
- **(R4, a=2)** The square condition is y² = Q t² + 4DC t + 36D², where Q = s(s+4D) = (s+2D)² − (2D)² and C = s² + sD + 3s + 6D.
  This conic has the rational point (0, 6D), the F = 6 family, so it has an explicit rational parametrization.
- Planted toy (A=5, p=3, a=2, r=7) satisfies all four: F=22, G=48, t=4.

**Failed approaches (recorded):**
- Enumerating t: about 1e44 values, larger than the r-range.
- Enumerating F: about 1e61 values.
- Divisor problem per r: needs factoring each value.
- Continued-fraction / Legendre criterion: |N1| ≈ 16s⁴ ≫ √Q.
- LMM generalized Pell: the regulator of Q ≈ 1e122 is out of reach.
- Coron bivariate Coppersmith: needs XY < W^{1/3} ≈ 1e52, but XY ≈ 1e95.
- CRT from R1 + R2: gives only a density statement.

**No finite cover yet.** Next I try factoring the conic as (y − ct)(y + ct) = 4D(Ct + 9D − Dt²) with c = s + 2D, together with the N1/M0 congruences.

## Status
Hits: 0. Family closure: none. Blocker: none. Nothing needs Pascal. No job is running.
