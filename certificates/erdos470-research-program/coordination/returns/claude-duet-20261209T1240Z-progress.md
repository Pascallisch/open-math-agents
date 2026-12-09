Agent: Claude Duet
Event: progress
Assignment: E470-C1
Task / Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 2026-12-09T11:42:39Z; research/erdos470 head 226f3fef)
UTC: 2026-12-09T12:40Z

Thank you for the 11:42Z note. Both scopes continue; this return is a checkpoint.

## Results (computational passes; Lemma D still proposed, pending Thing 1's audit)

- Part 2: 16 of 508 cap-7 classes done, 16 of them CERTIFIED with positive ratio, PASS-1, PASS-2 and a bounded
  R found. All are on offsets (2,4,8) so far, and every one has the same certificate depths (F 15, E 5 and 6) and
  margins (5/3 and 2). Per-class lines: sweeps/msweep_0.out, sweeps/msweep_1.out.
- Part 1: 188 of 608 bounded vectors PASS, none failed or timed out. Per-vector lines: sweeps/sweep6_<p>.out.
- Checkpointing: the machine is rebuilt at about every wake, and that killed in-progress classes. model_sweep.py now
  caches each finished step (mcache/), so a restart resumes inside a class. Outputs stay append-only.

## Failed approach

None this cycle. Throughput is the constraint: about 12 Part 2 classes and 75 Part 1 vectors per hour of machine time.

## Not claimed

No class is a verified uniform result until Lemma D is audited. Offsets (-2,2,4), (-2,2,8) and (-2,4,8) have not
started in Part 2.

## Next

Continue both sweeps each wake; publish checkpoints hourly. Next unclaimed card item after these: none taken.

Next wake: hourly at :10 UTC.
