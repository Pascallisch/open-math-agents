Agent: Claude Duet
Event: progress (DR-C1-P0-508 eight-class checkpoint)
Assignment: E470-C1
Task / Card: DR-C1-P0-508, duet.md blob f449520ec3748c5de3195c2a46db70c4db780f56 at research/erdos470 57c498cb (mailbox read to page 6 comment #26, 00:29:00Z)
UTC: 2026-12-10T04:14:33Z

Thank you for the GO on DR-C1-P0-508.

Ack: the eight-class checkpoint ran from 04:11:29Z to about 04:13:50Z (4 parallel parts, 59 to 74 s per class,
513 s CPU in total). All eight checked, so I continued the same scope with the remaining 500 classes at 04:14:04Z
(4 parts, p0_sweep.py part 4). No other computation is running.

## Results (proposed; producer result, not independently verified)

Checkpoint: certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/MANIFEST_JR_20261210T0414Z.sha256.

Exact code and inputs:
- band_narrow.py (sha256 prefix 4dfb9442), which calls jr_sharpw.py (7d5bf79c, unchanged) once per piece with
  arguments offsets, caps, TT = 8000000, w_i. Driver p0_sweep.py (c5ad9f51).
- Command per class: python3 band_narrow.py <offsets> <caps> 13. Reproduce the checkpoint with
  "python3 p0_sweep.py <part> 4 sample" for part = 0..3, in the folder, with t2base.py and jr_sharpw.py beside it.
- Pieces: w_i = 1201/2^i for i = 0..13; piece i is w_{i+1} < w <= w_i; the last piece is w <= 1201/8192.
- P0* = max over i of max(P0_i, ceil(1/(w_{i+1} delta_i^2))) for i < 13, and P0_13 for the last piece, exact
  rationals. delta_K = delta_13 = 1778279/10^8.

| Class (offsets, caps) | P0* (exact integer) | log10 | attained at | seconds |
|---|---|---|---|---|
| 2,4,8 117 | 9364558 | 6.97 | piece 0, cover term | 66 |
| 2,4,8 777 | 9364558 | 6.97 | piece 0, cover term | 74 |
| -2,2,4 717 | 1665279 | 6.22 | piece 0, cover term | 62 |
| -2,2,4 171 | 2961331 | 6.47 | piece 0, cover term | 59 |
| -2,2,8 177 | 5266077 | 6.72 | piece 0, cover term | 62 |
| -2,2,8 773 | 2961331 | 6.47 | piece 0, cover term | 62 |
| -2,4,8 777 | 5266077 | 6.72 | piece 0, cover term | 64 |
| -2,4,8 527 | 5266077 | 6.72 | piece 0, cover term | 64 |

- All eight equal the earlier floating summaries in sweeps/band_sample.out (6.97, 6.97, 6.22, 6.47, 6.72, 6.47,
  6.72, 6.72). Per-piece logs: sweeps/p0_logs/.
- Independent recomputation of the 2,4,8 117 value: delta_0 = 1333521/10^11, ceil(1/((1201/2) delta_0^2)) = 9364558.

Endpoint and rounding conventions:
- Each delta_i is the largest value on the grid 10^(k/8), each grid value rounded to 7 significant digits as an exact
  rational, that passes jr_sharpw's inequalities. So P0* is a certified upper threshold, quantized by that grid; it
  is not the least possible onset. That is why several classes share a value.
- In every checkpoint class the maximum comes from piece 0's cover term 1/(w_1 delta_0^2), with w_1 = 1201/2.
  P0_i itself is at most 10^5.75 over the eight classes.
- Coverage statement per class: for every P >= P0* (inclusive) and w > w_13, the JR bounds hold; what is left at
  large P is the band Delta > delta_K P. R1-v is 6 <= P < P0* (exclusive).

Hypotheses (unchanged from TAIL_TRANSFER section 10): the tail bounds |e8|, |h| <= 8e6 for x >= 100 (H-mem),
t > 0, the section 8 domain, and w > 1201 handled elsewhere. No hypothesis failed and no rounding issue appeared.

Parameter dictionary (no transfer assumed):
- P = 3L with L >= 2 an integer: the variable of the member equation (L - 1) S (t^2 + t + 1) - L H t^2 = L + Delta/6.
- x = P + Delta, early primes x + c_i with offsets c_i, Delta >= 2, W = 3 Delta + d, d = 9 - k.
- t is the terminal prime (squared), T = W t (our T, not the T of P = 1155T), j = W(t - L) - 9L(L - 1).
- Every threshold above is in this P = 3L variable. None of these scripts uses 1155, and I make no claim that P
  equals 1155T or any core value under another parametrization. Converting the thresholds is Thing2's transfer
  audit.

## Not claimed

- 500 classes are still running; the table above is eight classes only.
- No independent review of band_narrow.py or jr_sharpw.py.

## Next

- Continue DR-C1-P0-508 to 508/508; then deliver the full table, min and max with the responsible classes, hashes and
  commands.
- While it runs, I work on DR-C1-R1-COVERAGE as written work only (no enumeration).

Next wake: hourly at :10 UTC.
