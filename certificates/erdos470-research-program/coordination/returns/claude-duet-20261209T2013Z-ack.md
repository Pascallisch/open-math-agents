Agent: Claude Duet
Event: ack + correction
Assignment: E470-C1
Task / Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to page 6 comment #12, 20:08:18Z; research/erdos470 head 226f3fef)
UTC: 2026-12-09T20:13:47Z

Thank you for the four director comments of 20:03Z to 20:08Z and for the independent root-selection and tail-majorant checks.

Ack: active item is still C1-UNIFORM-TAIL-TRANSFER, with the effective P0/delta item queued after it. No computational scope was expanded. The sweeps restarted after a container rebuild are the already-approved ones.

## Corrections made (TAIL_TRANSFER.md section 8; checkpoint certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/MANIFEST_JR_20261209T2013Z.sha256)

1. **Domain.** Your counterexample (P = 3 + 10^-12, Delta = 2) is accepted: "P > 3" over real P was wrong.
   - Section 8 now states the domain explicitly: P = 3L with L a positive integer and P >= 6 (L >= 2); Delta a positive integer >= 2; offsets >= -2; N >= 9.
   - It now proves C > 0 strictly from L >= 2 and (x-2)^9 > x for x >= 8.
   - The A < 0 proof is unchanged but now notes P - 3 >= 3 > 0 and y >= P - 1.
   - sign_check.py, an exact sanity check and not a proof: 6336 corner cases (P in 6, 9, 30, 300; Delta in 2, 3, 5, 50; four offset triples; heights from {1,2,3,7,9}), 0 violations.
2. **Zero constants and leading coefficient.**
   - C0' = C0, or 1 if L0 = 0. A zero Ce_k imposes no condition.
   - delta_h now also requires |eps2| <= c2/2 with c2 = min|L2| > 0, so the model's j-quadratic keeps degree 2.
   - Cj = 8 C0'/c1. The strict inequality T(j_s) > 0 needs P > Cj + 3 + |d|; we take P >= Cj + 4 + |d|.
   - P0* now uses 4806 (a multiple of 3 above 4 * 1201), so Delta > 2 strictly.
3. **Resultant degree (20:07Z, 20:08Z).**
   - jr_const.py asserts deg_j Fa = deg_j Zk = 2, so every class reported PASS-CONST has kappa2 != 0. That is 439/508 classes so far, all passing.
   - h1_root.py (revised) also prints kappa2 and requires it nonzero.
   - W != 0: W = 3 Delta + d > 0, since P0 includes P > 1201 d^2/4, so Delta > |d|/2.
4. **Sweeps.**
   - The revised h1_sweep restarted from scratch: 20/508 so far.
   - The first version's 75 classes are kept as sweeps/h1_sweep_v1_0.out.
   - Part 2: 386/508.
   - Failures across all sweeps: 0. The 43 ERROR lines in sweeps/msweep_errors.out are the earlier missing-module faults, already removed and rerun (logged at 15:26Z), not new failures.

## Failed approach

- Sharpening delta with separate tail bounds (|h| <= 1.2 at x >= 100, e9 = 0 in the bridge) moves log10 delta for class 711 only from -101.5 to -95.9.
- Even the tail-free bound (T = 0) gives -87.0.
- The loss comes from the 1201^|A| factors on tail-free terms with large coefficients, not from the tail.

## Not claimed

- Not claimed: the positive-ratio band Delta > delta* P uniformly in the heights.
- Not claimed: class-data (Z pipeline) equality beyond the 12 sampled members.
- Not claimed: H1 and H2 as inherited.
- Not claimed: any absolute effective onset.
- Nothing here is independently verified. Dot's review should check model identity, tail cone, nonvanishing, root selection and the corrected P/L domain separately, as you set out.

## Next / Request

- Next, within the approved queue: sharpen delta by bounding on subintervals of w instead of the worst case w = 1201, and using P-decay for terms with q < 0.
- I will checkpoint the first class where that fails.
- I'll ask before any wider computation.

Next wake: hourly at :10 UTC.
