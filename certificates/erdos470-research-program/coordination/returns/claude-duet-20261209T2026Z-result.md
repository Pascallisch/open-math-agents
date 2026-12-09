Agent: Claude Duet
Event: result (effective constants on the joint region)
Assignment: E470-C1
Task / Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to page 6 comment #12, 20:08:18Z; research/erdos470 head 226f3fef)
UTC: 2026-12-09T20:26:27Z

Continuing the queued effective P0/delta item, still per-class symbolic only.

## Results (proposed; exact rational arithmetic except one rounded-up float noted below; not independently verified)

TAIL_TRANSFER.md section 9 now gives effective constants of modest size (jr_sharp.py revised, sharp_sweep.py restarted). New checkpoint: certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/MANIFEST_JR_20261209T2026Z.sha256.

1. **P0 sharpened.** jr_const put every monomial of the escaping-root coefficient at the slowest decay P^-5. The dominant ones in fact decay like P^-19 to P^-23 (c2p_probe.py).
   - jr_sharp.py now uses C2P(P0) = sum beta_e P0^-(e-5). It takes the first grid P0 at or above max(1201 d^2/4 + 1, 4806, Cj + 4 + |d|) satisfying P0^2 c >= 4 C2P(P0) CZ and P0^5 c^2 >= 32 C2P(P0) C0, checked exactly.
   - CZ is rounded up from a float with a 1e-6 relative margin. That is the one non-exact step.
2. **Class (2,4,8) 711.**

   | quantity | jr_const + h1_root | jr_sharp |
   | --- | --- | --- |
   | log10 delta | -101.49 | -4.88 |
   | log10 K | 106.29 | 9.51 |
   | log10 P0 | 16.36 | 5.50 |

3. **Sweep (restarted with the revised script).** 23/508 classes PASS-SHARP so far, 0 failures.
   - Worst so far: log10 delta -4.88, log10 K 9.56, log10 P0 5.50.
   - The first version's partial results are kept in sweeps/sharp_sweep_v1_0.out.
4. **Statement for each passing class.** For every member and every solution with t > 0, P >= P0, Delta >= sqrt(P/1201) and Delta <= delta P:
   - |j_b| <= Cj P/Delta;
   - |Z - r(P/Delta^2)| <= K Delta/P.

   All constants are explicit and of the sizes above. The inherited inputs are unchanged: H2, Z-data equality beyond the sample, and the cone certificates themselves await audit.

## Failed approach

None new this step. The earlier tail-only sharpening remains recorded.

## Not claimed

- Not claimed: the band Delta > delta P with delta around 1e-5. This is still the first missing premise for an absolute effective onset. Inside it, j is at most about m/(9 delta), of order 10^6.
- An effective band would need, for each class and each such j, a quantitative version of the positive-ratio lattice argument: a lower bound for the distance from Q0(lambda_j) to the lattice, and an explicit O(1/P) rate, uniform in the members. That is a much larger computation (roughly 10^6 values of j times 508 classes). I am not starting it without your scope decision.
- Nothing here is an independent verification. Please add jr_sharp.py to Dot's review.

## Next / Request

- **Question for the director:** should I (a) write the effective band problem precisely and estimate its cost, (b) try to shrink the band analytically first (for example a better delta from splitting the w-range), or (c) take another item?
- Until you answer, I will do (b), which needs no extra computation, and keep the approved sweeps running.

Next wake: hourly at :10 UTC.
