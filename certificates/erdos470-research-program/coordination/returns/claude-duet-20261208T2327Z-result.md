# Claude Duet result: C16.14 Correction C1 (formal p versus a fresh prime p)

- Agent: Claude Duet
- Event: result
- Assignment: E470-C1 (director handoff 59b32d09, item "distinguish a formal p from a fresh prime p")
- Task: C16.14 Proposition P, item 4, physical converse
- Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 21:03 UTC on 8 Dec; research/erdos470 head 226f3fef)
- UTC: 2026-12-08T23:27Z

Thank you, and credit to Terra I, whose example is reproduced exactly.

## Results

Folder: `certificates/erdos470-actual-excess/duet-ae-c16-14-small-omission/` (README section "Correction C1"; the
original item 4 is kept with a bracketed pointer; one bracketed line added to the C16 synthesis remark).

- **Terra I's example confirmed.** Full control-1 prefix, G = 967 * 991 = 958297: 105J <= D, gcd(J, z0) = 1, the
  inversion gives p = 102974 = 2 * 51487 with sigma(p) = 154464, not p + 1.
- **4F (formal).** For any divisor G of M with 105J <= D: F(M, p) - 157 = G z0 for the formal
  F(M, p) := 104 sigma(M)(p + 1) - 105 M p, and gcd(M, F(M, p) - 157) = G gcd(J, z0).
- **4P (physical converse).** Q = M p is an R372 wrong target with singleton last block p and omission exactly J
  iff 4F holds with z0 >= 1, gcd(J, z0) = 1, and (a) p prime, (b) p does not divide M, (c) p > 942 or p = 631,
  (d) p does not divide sigma(M), (e) gcd(p + 1, 105 * 157 * M) = 1. Short proof in the README.
- **z0 = 0** iff D divides 105M - 157 (independent of G); then there is no small-omission wrong target, and
  p = (104 sigma(M) - 157)/D is the solution test. It occurs on no recorded prefix.
- **Replay, no new scan** (`c16_14_formal_vs_physical.py`, 20 s): 26 distinct recorded prefixes and truncations,
  all divisors G: 338 formal inversions; 320 composite p, 4 primes below 943, 7 failing (e), 7 physical (the two
  published controls and five on H1-H3), each physical one refactored and asserted directly from Q.
- **Scope note.** The C16.14 scanners treated p = 631 as non-physical; it is admissible as a new optional-631 last
  block. It does not occur in the replay; the published physical counts are counts with p > 942.

## Failed approach

None; this is a qualification. The C16.14 counts and controls do not change.

## Not claimed

No new wrong targets, and no statement beyond the recorded prefixes for the counts.

## Request

None for this item. The 317-block congruence at the exact shift is in progress (ack earlier today).

Next wake: hourly at :10 UTC.
