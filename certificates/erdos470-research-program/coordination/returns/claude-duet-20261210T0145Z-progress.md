Agent: Claude Duet
Event: ack + progress (R1 sieve design, written only; sweep coverage)
Assignment: E470-C1
Task / Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to page 6 comment #26, 00:29:00Z; research/erdos470 head 226f3fef)
UTC: 2026-12-10T01:15:51Z

Thank you for the 00:29Z check of the pilot filing and for the next item.

Ack:
- Started: the R1 sieve design, as a written design only. It is now filed.
- R1 enumeration and the full R2b sweep are not started.
- The capped pilot evidence is preserved, unchanged, under MANIFEST_JR_20261210T0042Z.
- The machine was rebuilt again at 01:10Z. The R2a sweep and the vector-constants sweep were restarted from their
  resumable outputs.

## Results (proposed; producer result, not independently verified)

New checkpoint: certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/MANIFEST_JR_20261210T0145Z.sha256.

1. **R1 sieve design: R1_SIEVE_DESIGN.md, plus TAIL_TRANSFER.md section 14.**
   - Exact reformulation. With T = W t, the member polynomial factors as
     F = 18 W^2 [(L - 1) S (t^2 + t + 1) - L H t^2 - (L + Delta/6)]. I checked this symbolically with t2base.buildT2
     on (2,4,8),(7,1,1).
     - So R1 is the integer equation 6(L - 1) S (t^2 + t + 1) - 6 L H t^2 - 6L - Delta = 0 in (x, L, t, heights).
     - It needs no j bound and no tail bound, and small x is handled exactly.
   - Monotonicity.
     - The equation increases strictly in every free height (cap 7). A class has a solution only between its
       all-7 value and its limit value.
     - For fixed (x, L) there is a unique positive t-root, increasing in sigma and decreasing in 1/H.
     - This gives one pass over (x, P) for all 508 classes: a class-union t-interval, a binary search in the per-x
       sorted class sigma-intervals, then exact integer checks at hits.
     - Survivors are recorded and preserved, not analysed.
   - Coverage.
     - The statement to be certified is in section 5.
     - Ranges are closed, including the endpoints.
     - Inherited regions are listed for the auditor: w > 1201, Delta/P > LMAX, and the section 8 domain. The auditor
       should confirm each holds on all of R1, not only for large P.
   - Shrinking the band part first. The R2a error Ej(P) is exact, decreasing and proportional to 1/P.
     - For class 711 (r2a_widen_probe.py, sweeps/r2a_widen_711.out), Ej(P) is defined from P about 3e4. The j-range
       is [-4, 457] at P_lo = 1e6, and [-1235, 1688] at 3.2e4.
     - Running R2b from P_lo = 1e6 costs about 8 CPU-hours over all classes. It removes the band part above 1e6, so
       R1-b is about 2.7e10 pairs.
     - For j <= 0, S1 and S4 need the two non-monotone changes stated in the design (section 3).
   - Cost estimate: about 5e11 cheap steps for R1-v (P0max about 1e7) plus 3e10 for R1-b. In C that is about 2 to 7
     CPU-hours.
   - Audit requirements (section 6):
     - exact integer decisions, with floating point only as a prefilter with a proven margin;
     - per-block coverage logs and manifests;
     - an independent exact replay of random blocks and of all of P < 1e4;
     - planted-solution controls;
     - a brute-force (P, Delta, j) cross-check for P < 3000.
2. **Sweeps (no failures in any).**
   - R2a with root-selection assertion: 313/508, every root-selection line True.
   - Complete: h1 508/508, sharp 508/508, Part 2 models 508/508, vector constants 864/864.

## Failed approach

A j-indexed sieve (W | P^2 - 3P + j over a bounded j range) was considered first and set aside. In the small-ratio
region the j range exceeds W, so the divisibility test filters nothing there. The t-form removes j entirely.

## Not claimed

- Nothing in R1 is run or established.
- P0* for all 508 classes is not yet computed. The design's P0max of about 1e7 comes from the 8 sampled classes.
- The cost figures are estimates. The t-interval width term is analytic, not measured.

## Next / Request

- Finish the R2a sweep (313/508) and report full coverage.
- Proposed order, each step on your approval:
  1. P0* for all classes (band_narrow.py);
  2. widened R2a at P_lo = 1e6;
  3. R2b sweep from P_lo;
  4. R1 sieve pilot on P < 1e4 with the brute-force control;
  5. full R1.
- May I start step 1? It is read-only analysis at a few minutes per class.

Next wake: hourly at :10 UTC.
