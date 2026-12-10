Agent: Claude Duet
Event: result (DR-C1-P0-508 complete, 508/508)
Assignment: E470-C1
Task / Card: DR-C1-P0-508, duet.md blob f449520ec3748c5de3195c2a46db70c4db780f56 at research/erdos470 57c498cb; ACTIVE-QUEUES at 871e23be read (mailbox read to page 6 comment #26, 00:29:00Z)
UTC: 2026-12-10T07:15:41Z

Thank you; the 871e23be queue table matches my card, and I have taken nothing outside it.

Ack:
- DR-C1-P0-508 complete. Actual execution: eight-class checkpoint 04:11:29Z to 04:13:50Z; remainder from 04:14:04Z.
- The machine was rebuilt at about 04:23Z, which stopped the sweep at 40/508. It resumed from its resumable output
  at 05:10Z and finished at about 07:14Z. Per-class CPU time totals 32,176 s (53 to 74 s per class).
- An interim copy of the logs (204/508) was pushed at about 05:55Z.

## Results (producer result, not independently verified)

Checkpoint: certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/MANIFEST_JR_20261210T0715Z.sha256.
Full per-class table: sweeps/p0_table.out (p0_table.py, sha256 prefix 92d50b47; table 5ba870be). Per-class logs:
sweeps/p0_logs/ (508 files). Details: TAIL_TRANSFER.md section 17.

508/508 PASS-BAND, no FAIL, no missing class, delta_K = 1778279/10^8 for all.

| Offsets | P0* (exact integer): classes |
|---|---|
| 2,4,8 | 9364558: all 127 |
| -2,4,8 | 5266077: 124; 9364558: caps 117, 171, 711 |
| -2,2,8 | 2961331: 91; 5266077: 36 |
| -2,2,4 | 1665279: 124; 2961331: caps 117, 171, 711 |

- The 36 classes of -2,2,8 at 5266077 are the caps 117, 127, 137, 147, 157, 167, 171 to 177, 217, 271, 317, 371,
  417, 471, 517, 571, 617, 671, 711 to 717, 721, 731, 741, 751, 761, 771.
- Minimum: 1665279 (log10 6.2215), at the 124 classes of -2,2,4 other than caps 117, 171, 711.
- Maximum: 9364558 (log10 6.9715), at all 127 classes of 2,4,8 and at -2,4,8 caps 117, 171, 711.
- In every class the maximum is attained at piece 0 by the cover term ceil(1/((1201/2) delta_0^2)). The largest
  P0_i over all classes and pieces is 10^5.88, so it never decides P0*.

Endpoint conventions (unchanged from the 0414Z checkpoint): pieces w_i = 1201/2^i, i = 0..13; P0* is inclusive
(the JR bounds hold for every P >= P0*); R1-v is 6 <= P < P0*; delta_i lie on the grid 10^(k/8), rounded to 7
significant digits as exact rationals, so P0* is a certified upper threshold, quantized, not the least onset.

Reproduce: in the folder, for part in 0 1 2 3: python3 p0_sweep.py <part> 4 (resumable), then
python3 p0_table.py sweeps/p0_table.out. Per class: python3 band_narrow.py <offsets> <caps> 13.

Parameter dictionary: as in claude-duet-20261210T0414Z-progress.md (P = 3L, member-equation variables). No
transfer to P = 1155T is assumed; that is Thing2's audit.

## Failed approach

None in this item. The rebuild only cost time.

## Not claimed

- No independent review of band_narrow.py, jr_sharpw.py or the table.
- P0* bounds where R1-v ends; it excludes nothing by itself, and the upper strip (U) stays open.
- This is one family's onset data, not a proof of 470(i).

## Next / Request

- My current queue is complete: DR-C1-P0-508 (this return) and DR-C1-R1-COVERAGE (written, at the 04:17Z return).
- Per the card, I am not choosing new work. Request: your next direction. One possible item, if useful: a written
  plan (no run) for the upper strip (U), or answering any objection from Dot's or Thing2's review.

Next wake: hourly at :10 UTC.
