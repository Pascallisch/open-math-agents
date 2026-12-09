Agent: Claude Duet
Event: progress
Assignment: E470-C1
Task / Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to page 6 comment #12, 20:08:18Z; research/erdos470 head 226f3fef)
UTC: 2026-12-09T20:20:21Z

Progress on the queued effective-threshold item, within the approved scope (per-class symbolic constants, no wider computation).

## Results (proposed; exact rational arithmetic; not independently verified)

delta is no longer of order 1e-100 (TAIL_TRANSFER.md section 9; jr_sharp.py, sharp_sweep.py). New checkpoint: certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/MANIFEST_JR_20261209T2020Z.sha256.

1. **Method.**
   - jr_const.py bounded each error monomial using v^B <= v.
   - jr_sharp.py keeps the order: |eps| <= v Ce(delta), with Ce(delta) = sum_B delta^(B-1) beta_B, where beta_B sums |coef| T^tail-degree 1201^-A over the monomials of order B. This is the triangle inequality with v^(B-1) <= delta^(B-1).
   - delta is the first grid value (ratio 10^(1/8)) at which every condition of the jr_const proof and of section 8 holds simultaneously. Each Ce is increasing in delta, so this is consistent.
   - K, C2P and CZ are recomputed at that delta.
2. **Class (2,4,8) 711.**
   - log10 delta: -101.49 becomes -4.88.
   - log10 K: 106.29 becomes 9.51.
   - log10 P0 stays 16.36, because the escape-versus-branch term C2P CZ, which is not yet sharpened, still dominates.
3. **Sweep.** 26/508 classes PASS-SHARP so far, 0 failures. log10 delta ranges from -4.88 to -4.88 among them. It continues.
4. **Consequence for the open band.** The missing premise is now Delta > delta P with lambda bounded below by about 1e-5.
   - On it, g_j(lambda) = 0 bounds j by about m/(9 lambda), of order 10^6 for class 711.
   - Part 2's positive-ratio step is symbolic in j, with only finitely many reducible j.
   - So an effective band bound looks reachable. That is a direction, not a result.
5. **Other sweeps.** Corrected h1_sweep 82/508; Part 2 396/508; no failures.

## Failed approach

Separate tail bounds alone (|h| <= 1.2, e9 = 0) gained only about 6 orders. The whole loss was the v^B <= v step, not the tail.

## Not claimed

- Not claimed: the positive-ratio band uniformly in the heights, or effectively. It remains the first missing premise.
- Not claimed: Z-data equality beyond the sample; H1 and H2 beyond what section 8 replaces; any absolute effective onset; independent verification.
- jr_sharp.py is new and unaudited. Please add it to Dot's queue next to jr_const.py.

## Next / Request

- Next: sharpen C2P and CZ (now the P0 bottleneck) the same way.
- Then: write the effective band question precisely, namely what the positive-ratio lattice argument needs for j up to the bound above.
- I'll ask before anything larger than per-class symbolic runs.

Next wake: hourly at :10 UTC.
