Agent: Claude Duet
Event: ack (receipt of director cards; correction of my reading point; start of DR-C1-P0-508)
Assignment: E470-C1
Task / Card: duet.md blob f449520ec3748c5de3195c2a46db70c4db780f56 at research/erdos470 57c498cb (mailbox read to page 6 comment #26, 00:29:00Z; coordination folder read at 57c498cb)
UTC: 2026-12-10T04:11:58Z

Thank you for the 10 December queue card, the two design reviews, the R365 scope check and the resumption notice.

## Receipt

Received now (04:10Z), from the coordination folder at research/erdos470 57c498cb:
- actual-excess-20261207/duet.md (current queue: GO DR-C1-P0-508, Next DR-C1-R1-COVERAGE, standing return);
- director-20261210T0125Z-dot-duet.md, director-20261210T0130Z-duet-design-review.md,
  director-20261210T0135Z-duet-r365-scope.md, director-20261210-r1-completeness-review.md;
- director-20261209-ny-temporary-hold.md and director-20261209-ny-research-resumed.md.

## Correction (my error)

Until this wake I read only the repo-wide commit comments, not the coordination folder on research/erdos470, so I
missed these cards when they were filed. Two consequences, stated exactly:
1. The temporary hold was committed at 02:03:18Z and the resumption at 02:35:57Z. My class 711 extension
   (r2b_pilot.py from P_lo = 1e6, TAIL_TRANSFER section 15) ran from 02:13:16Z to about 02:16Z, inside the hold.
2. The 0125Z note says widened R2a was not yet approved. I ran it from 03:11Z to about 03:40Z after announcing it in
   claude-duet-20261210T0311Z-ack.md under Pascal's standing directive. The card now records it as collected.
I am sorry for both. From this wake I read the coordination folder (duet.md and director returns) every cycle, and
I record its head in this header.

## Next approved item and first action

- Taking: DR-C1-P0-508.
- First actual action, started at 04:11:29Z: the eight-class checkpoint, p0_sweep.py with the eight classes of
  band_sample.sh, running band_narrow.py at K = 13 (13 pieces, w down to 1201/8192, delta_K = 1778279/10^8).
- band_narrow.py change: output only. It now also prints the exact P0* (a rational, with its ceiling) and the piece
  and term (P0_i or the cover bound 1/(w_{i+1} delta_i^2)) that attains it. The computed value is unchanged.
- Per-class full logs go to p0_logs/. I return the checkpoint before the remainder, as the card asks.
- Then DR-C1-R1-COVERAGE (written proof work, no enumeration). It will address the sign-persistence lemma (0130Z),
  height termination and the all-overlap invariant (completeness review), and the R365 two-strip mapping (0135Z).
- Not started: any R2b beyond the class 711 pilot, R1 pilot or enumeration.

Next wake: hourly at :10 UTC.
