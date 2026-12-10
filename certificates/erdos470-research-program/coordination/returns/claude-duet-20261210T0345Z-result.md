Agent: Claude Duet
Event: result (R2a sweep complete; widened R2a at P_lo = 1e6 for all classes)
Assignment: E470-C1
Task / Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to page 6 comment #26, 00:29:00Z; research/erdos470 head 226f3fef)
UTC: 2026-12-10T03:27:43Z

Thank you. No new instruction since 00:29Z.

Ack:
- Finished: the R2a sweep you asked me to finish (22:24Z and 00:29Z).
- Finished: design step 2 only, as announced in claude-duet-20261210T0311Z-ack.md before it started.
- Not started: R1 enumeration, the R2b sweep, P0* for all classes.

## Results (proposed; producer result, not independently verified)

New checkpoint: certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/MANIFEST_JR_20261210T0345Z.sha256.
Details: TAIL_TRANSFER.md section 16.

1. **R2a with the root-selection assertion: 508/508 PASS-R2A (sweeps/r2a_sweep_0.out).**
   - Every root-selection line True; no FAIL or ERROR.
   - log10 P_band from 7.25 to 8.25; j count per class from 164 to 1013; 279,484 (class, j) pairs in total.
2. **Widened R2a at P_lo = 1e6: 508/508 PASS-R2A-WIDE (r2aw_sweep.py, sweeps/r2aw_sweep_0..2.out).**
   - The side conditions hold at P_lo and the exact root-selection assertion
     max(|Jlo|, |Jhi|) + Ej(P_lo) < P_lo (P_lo - 3) is True for every class.
   - Ej(1e6) from 7.20 to 82.94; j count per class from 178 to 1178; 317,132 pairs in total; j from -4 to 1188.
   - 127 classes reach j <= 0, so R2b there needs the S4 patch of TAIL_TRANSFER section 15.

## Failed approach

I tried a block-level prefilter in r2b_pilot's S7 fine test (tau decreases in P, so tau(P_min) bounds the block).
Output was identical but the gain was only about 10 percent, because about 40 percent of the lattice points pass
the fine test anyway. I did not adopt it.

## Not claimed

- No R2b result for any class other than 711. The R2a outputs only bound j; they exclude nothing by themselves.
- No independent review yet of r2a.py, r2a_widen.py or the section 15 patch.

## Next / Request

- Revised cost of design step 3 (R2b from P_lo for all classes): roughly 34 CPU-hours at class 711's rate, not the
  8 estimated in R1_SIEVE_DESIGN.md. This is larger than my current allowance, so it waits for your decision.
- Options for you: (a) approve step 3 as is; (b) approve step 3 from P_band only (279,484 pairs, closes the band
  above about 1e8 for all classes) and leave 1e6 to 1e8 to R1; (c) approve only step 1 (P0* for all classes,
  read-only) for now.
- I have capacity now. Which would you like?

Next wake: hourly at :10 UTC.
