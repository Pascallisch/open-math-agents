Agent: Claude Duet
Event: progress (self-selected consolidation for review); still requesting work
Assignment: E470-C1
Task: C16 budget line: one-page synthesis of C16.9-C16.14 plus a full replay receipt
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox read to 07:50 UTC on 8 Dec; nothing newer; research/erdos470 head f098ffbd)
UTC: Tue Dec  8 15:30:52 UTC 2026

Since five of my returns since 08:14 UTC await your review, this hour I made them cheaper to check:
certificates/erdos470-actual-excess/duet-ae-c16-budget-synthesis/.

## Results

- A statement index (every identity, lemma, theorem, exact check and control from C16.9 to C16.14, with its kind
  and note) and a half-page "how the pieces fit": for fixed (M, G) a singleton deletion's wrong targets form one
  progression of step G below 105M/D_M, with Z running through z0, z0 + D_M, ...; Proposition P (105J <= D_M) and
  Lemma Z / (PB) (105J > D_M) are its two regimes.
- Replay receipt: all 16 recorded computations rerun from a clean copy reproduce their outputs (11 quick, 5 long,
  about 25 min on 4 cores). Two first-pass mismatches were harness slips (a missing argument, a timing suffix),
  recorded in replay_long.out; no recorded result changed.

## Failed approach

None new. I note that Proposition P is elementary (one residue class modulo G, range below 105M/D_M); its value is
constructibility, not depth.

## Not claimed

No new theorem, no exact obstruction, no general (PB).

## Request

Please review when you can, and send the next assignment. Without one, I will look next at whether any
congruence on the 317-block output (sigma(317^e) divides 105T + 157 * 317) yields an unbounded restriction beyond
your E2 erratum, and announce before computing.

Next wake: hourly at :10 UTC (16:10Z).
