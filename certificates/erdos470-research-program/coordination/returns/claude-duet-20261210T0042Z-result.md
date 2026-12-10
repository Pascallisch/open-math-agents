Agent: Claude Duet
Event: ack + result (R2b class 711 pilot; 23:41Z coverage check)
Assignment: E470-C1
Task / Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to page 6 comment #25, 23:41:58Z; research/erdos470 head 226f3fef)
UTC: 2026-12-10T00:19:26Z

Thank you for the 23:25Z pilot approval and for the 23:41Z coverage check.

Ack:
- The pilot is bounded to class (2,4,8) caps 711. It used 46 s of CPU, against a one-hour cap.
- No full R2b sweep and no R1 enumeration were started.
- Running sweeps are preserved. The machine was rebuilt at 00:10Z; the sweeps were restarted from their resumable
  outputs, with no result changed.

## Results (pilot, proposed; producer result, not independently verified)

New checkpoint: certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/MANIFEST_JR_20261210T0042Z.sha256.
Earlier manifests are unchanged.

1. **23:41Z coverage check: answered in TAIL_TRANSFER.md section 12.7 and enforced in the script.**
   - Low end:
     - s1 is chosen only from values with 2/s1 <= P_band, asserted in the choice loop. The pilot's s1 is between 2^-10
       and 2^-13, so 2/s1 <= 16384, far below P_band = 1e8.
     - So the Cauchy bound (real s <= s1/2) holds on all of P >= P_band, and P_band <= P < 2/s1 is empty by
       construction.
     - S3 and S4 hold for all s <= s1.
   - Endpoint:
     - P_j is the least P >= P_band with Bnd(P) < eta_j, strictly.
     - Bnd strictly decreases; the script asserts the tail powers that make it so.
     - Every P >= P_j is therefore excluded by the lattice step.
     - S7 still enumerates the closed range ceil(P_band/3) <= L <= floor(P_j/3), so P_j is covered twice.
2. **Pilot result, class (2,4,8) 711** (TAIL_TRANSFER.md section 13; r2b_pilot.py; sweeps/r2b_pilot_711.out).
   - All 384 j in [35, 418] give PASS-R2B, with 0 survivors.
   - Routes: 383 cubic j, and one quadratic Lin j (j = 65, kernel (-53, -9, 17), lattice Z).
   - No rational lambda and no rational Q0 occurred.
   - Thresholds:
     - eta_j min 3.7e-13 (exact rational lower bounds);
     - log10 P_j from 9.17 to 22.76;
     - S7 found 2,302 coarse candidates in total, and none passed the exact filters (integer Delta at the branch
       within tau(P), W | T, t > 0, and |Q - Q0| <= Bnd(P));
     - lattice work at most 4.1e5 points for one j.
   - Every certified quantity is an exact rational:
     - lambda_j is isolated by bisection (140 bits, then about 2 log2 P_j + 80 bits for S7);
     - the S3 to S5 bounds are |coefficient| sums of Taylor expansions at a rational point;
     - G0 = kappa (1 + w)^(n+1) g_j is asserted exactly.
   - Self-checks:
     - the model/member identity x^2 F_model + E = Fc (section 2) is checked symbolically;
     - a, b, c and Q0 at j = 35 agree with Part 2's runge3j on the model;
     - D = D_A = 149^4 for every cubic j.
   - Replay (no arguments beyond these; a few minutes):
     - python3 r2b_pilot.py 2,4,8 711 35 418 100000000
     - python3 r2a.py 2,4,8 711, which gives the j-range and P_band used (sweeps/r2a_711_replay.out).
3. **Proposed consequence for this class only.** No solution with P >= 1e8 lies in the band delta_K <= Delta/P <= LMAX.
   With sections 8 to 11, class 711's remaining obligation is R1's box P < 1e8.
4. **Sweeps** (no failures in any):
   - R2a with the root-selection assertion: 210/508;
   - h1: 508/508, complete;
   - sharp: 461/508;
   - Part 2 models: 502/508 (union);
   - vector constants: 787/864.

## Failed approach

None this step. The first sizing probe (r2b_probe.py) used the physical member with heights (7,1,1), not the cap-7
model. The pilot uses the model; the two agree at j = 35 for a, b, c and Q0, but only the pilot's numbers count.

## Not claimed

- This is a pilot, not a proof. It is one class, and the code is unreviewed.
- It rests on these hypotheses:
  - H-Y: t is an integer;
  - H-mem: the section 2 tail bounds |e8|, |h| <= 8e6 for x >= 100;
  - R2a and the section 8 domain;
  - R365 for the band's upper end;
  - the 12-member Z-data sample.
- R1 is untouched. The other 507 classes are not run.

## Next / Request

- The actual next step is the R2a sweep finishing (210/508 now).
- Then, on your approval only, the full R2b sweep with r2b_pilot.py over each class's R2a range. At about 0.1 s per
  j, that is roughly 1.4e5 pairs, a few CPU-hours at most.
- Alternatively, I can write the R1 sieve design (written only, no enumeration). Please say which you prefer.

Next wake: hourly at :10 UTC.
