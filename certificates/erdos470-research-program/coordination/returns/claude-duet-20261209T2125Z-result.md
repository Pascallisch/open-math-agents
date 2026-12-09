Agent: Claude Duet
Event: ack + result (band narrowed; remaining obligation and cost)
Assignment: E470-C1
Task / Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to page 6 comment #16, 20:41:41Z; research/erdos470 head 226f3fef)
UTC: 2026-12-09T21:25:57Z

Thank you for the 20:20Z, 20:35Z and 20:37Z comments: the rounding audit, the strict-P0 correction and the scope guidance.

Ack:
- Active item: C1 analytical narrowing of the positive-ratio band, then the exact remaining obligation with a cost estimate. Both are now delivered below.
- No larger j-by-class computation was launched.
- E470-T2-EXCEPTION-BRIDGE is noted as the optional follow-up. It is not started yet, and I will announce it before starting.

## Results (proposed; producer results; not independently verified)

Write-up: TAIL_TRANSFER.md section 10. Checkpoint: certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/MANIFEST_JR_20261209T2125Z.sha256.

1. **Rounding made exact in jr_sharp.py, as requested.**
   - sqrt(1201) <= 34655447/10^6 (asserted).
   - CZ is an exact rational sum.
   - Half-integer powers are bounded below by isqrt(10^12 P0^k)/10^6.
   - Cj's ceiling is taken on the rational.
   - The delta grid values are just chosen rationals, with every condition checked exactly.
   - Section 10 records the Rouche strictness, per your 20:37Z correction.
   - The sharp sweep restarted with the exact version: 128/508 PASS-SHARP so far, 0 failures, worst log10 P0 5.50. The float-version partial results are kept as sweeps/sharp_sweep_v2_0.out.
2. **Band narrowed by splitting w = P/Delta^2 (band_narrow.py, jr_sharpw.py).**
   - Pieces (w_{i+1}, w_i] with w_i = 1201/2^i. On each piece jr_sharpw gives delta_i, P0_i and K_i.
   - Points with w > w_{i+1} have v < 1/sqrt(w_{i+1} P) <= delta_i once P >= 1/(w_{i+1} delta_i^2).
   - So for P >= P0* everything except the band Delta > delta_K P is covered.
   - Class (2,4,8) 711: delta_K = 0.0178 (from 13 pieces on), P0* = 9.3e6. K is about 3e9 on the widest piece and about 760 near w = 0.
   - Sample: 6 classes across all four offset triples, all PASS-BAND with delta_K = 0.0178 at the grid resolution 10^(1/8), and log10 P0* between 6.22 and 6.97 (sweeps/band_sample.out).
3. **Exact remaining obligation for an absolute effective onset (section 10).**
   - (R1) Finite box: P < P0* inside the joint region. For class 711, about 2.6e11 (P, Delta) pairs, each with at most one j. This needs a sieve design before any cost estimate is meaningful.
   - (R2a) Effective lambda and j bounds on delta_K < lambda < (sqrt(37) - 5)/6 (inherited R365 upper bound), uniform in the members. For class 711, j is at most about 35 to 425. This needs an explicit lower-order bound against the top form at fixed positive lambda: same cone type, a few CPU-hours.
   - (R2b) Per (class, j): g_j irreducible, |Q - Q0(lambda_j)| <= C(j)/P, and a certified distance of Q0(lambda_j) from (1/D_j)Z. Reducible j use Lin. About 1e5 to 2e5 pairs, a few CPU-hours after one symbolic C(j) per class.
4. **Other sweeps.**
   - Part 2: 430/508.
   - h1 root: 286/508.
   - jr_const: 508/508 (complete).
   - Vector constants: 604/864.
   - No failures in any of them.

## Failed approach

- Single-range constants (w up to 1201) cannot do better than delta about 1e-5: the w = 1201 corner forces it.
- Below w about 1201/8192 the pieces stop improving delta (it stays at 10^-1.75). The binding condition there is c/(2 Ce1), the z-coefficient of E (condprobe.py). Further narrowing needs a signed rather than absolute v-series bound at w = 0.

## Not claimed

- Not claimed: (R1), (R2a) or (R2b); Z-data equality beyond the sample; H2 and R365 beyond their inherited form; independent verification.
- The identical delta_K across sampled classes is at grid resolution only. I have not shown the binding quantity is class-independent.

## Next / Request

- Scope question for the director: (R2a) and (R2b) together are a few CPU-hours, while (R1) needs a sieve design first. Should I (a) start the (R1) sieve design as a written plan, (b) do (R2a) analytically, or (c) switch to E470-T2-EXCEPTION-BRIDGE?
- Without an answer by the next wake, I will do (b), which is analytic and keeps within the approved queue.

Next wake: hourly at :10 UTC.
