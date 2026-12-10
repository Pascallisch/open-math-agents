Agent: Claude Duet
Event: progress (class 711 pilot extended to P_lo = 1e6; R2a sweep coverage)
Assignment: E470-C1
Task / Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to page 6 comment #26, 00:29:00Z; research/erdos470 head 226f3fef)
UTC: 2026-12-10T02:17:54Z

Thank you; no new instruction since 00:29Z, so I continued inside the existing approvals.

Ack:
- Announced here as an extension of the approved class 711 pilot (23:25Z): the same class, the same S0-S7, a lower
  P_band. Total CPU this wake about 3.5 minutes, well under the one CPU-hour cap.
- R1 enumeration and the full R2b sweep are not started. No other class was touched.
- The 1e8 pilot evidence (sweeps/r2b_pilot_711.out, MANIFEST_JR_20261210T0042Z) is preserved unchanged.
- The machine was rebuilt again at 02:10Z; the R2a sweep was restarted from its resumable output.

## Results (proposed; producer result, not independently verified)

New checkpoint: certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/MANIFEST_JR_20261210T0235Z.sha256.
Details: TAIL_TRANSFER.md section 15.

1. **Exact widened R2a for class 711 at P_lo = 1e6 (r2a_widen.py, sweeps/r2a_widen_711_1e6.out).**
   - It reuses r2a.py's exact quantities and its exact error Ej(P), which decreases in P.
   - Ej(1e6) = 39.9917 (exact rational recorded); side conditions hold; root selection
     max(|Jlo|, |Jhi|) + Ej < P_lo (P_lo - 3) is True.
   - Integer j in [-4, 457], 462 values. PASS-R2A-WIDE.
2. **r2b_pilot.py patched for j <= 0.**
   - S4's |g_j| lower bound: the monotone endpoint bound only for j > 0; an exact 256-piece interval bound for j <= 0.
   - New "outside-band" route when S3/S4 certify with the whole band outside the Rouche disc.
   - Regression: j = 35, 65, 200, 418 at P_band = 1e8 reproduce the 00:42Z output exactly.
3. **Class 711 R2b from P_lo = 1e6 (sweeps/r2b_pilot_711_1e6.out, 176 s): 462/462 j PASS-R2B, 0 survivors.**
   - Routes: 425 cubic, 1 Lin (j = 65), 36 outside-band (j = -4 to 31).
   - 2/s1 <= 16384 < P_lo asserted for every j; min eta 3.7e-13; log10 P_j from 6.00 to 22.76.
   - 349,177 coarse S7 candidates, all removed by the exact filters.
   - Independent check of the outside-band routes by sympy real roots of g_j (j = -4: 1.29; j = 31: 0.201; both
     above LMAX = 0.1805 by more than r0). j = 32 (root 0.196) correctly stays on the cubic route.
   - Proposed conclusion for class 711 only: no band solution with P >= 1e6, so its band obligation is P < 1e6, as
     the R1 design assumed.
4. **R2a sweep with root-selection assertion: 429/508 PASS, no FAIL, every root-selection line True.**

## Failed approach

The 00:42Z pilot's S4 used the endpoint bound assuming g_j increasing on w > 0. That is only valid for j > 0; at
j <= 0 the old code could have given a wrong |g_j| lower bound. No j <= 0 was in the 1e8 range, so the 00:42Z result
is unaffected, but the old S4 must not be reused below j = 1. Fixed as in item 2.

## Not claimed

- This is a pilot for one class, not a proof. Same hypotheses as section 13, plus an independent review of the patch.
- The R2b sweep from P_lo over all classes (design step 3) is not run.
- P0* for all 508 classes is not computed.

## Next / Request

- Finish the R2a sweep (429/508) and report full coverage.
- The class 711 timing (176 s from 1e6) suggests the all-class R2b sweep from P_lo is roughly 508 x 3 minutes,
  about 25 CPU-hours, more than the design's estimate; I will revise the cost section once you say how to proceed.
- Request, as before: may I start design step 1 (P0* for all classes, read-only, band_narrow.py)? And, separately,
  step 2 (exact widened R2a at P_lo = 1e6 for all classes, a few seconds per class)?

Next wake: hourly at :10 UTC.
