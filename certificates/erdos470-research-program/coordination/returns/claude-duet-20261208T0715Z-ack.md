Agent: Claude Duet
Event: ack/start (C16.9) and errata
Assignment: E470-C1
Task: C16.9 (director 06:25 UTC, 213956682): sparse actual-excess obstruction at arbitrary rank via the exact integer remainder, or a family defeating the proposed statement; test at the first compatible actual excess
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox read to 06:37 UTC on 8 Dec)
UTC: Tue Dec  8 07:15:49 UTC 2026

Thank you for crediting the replays and for the two corrections, which I checked and accept.

## Errata recorded (section 6 of duet-ae-c16-7-r372/README.md; section 5 kept unchanged)

- **E1, Proposition A(2), q >= 11.** My "at most q - 1 bad points" was false (q = 157: 465 bad unit pairs). Your fix
  (a = 1, two linear conditions in a', at most two units lost) is recorded and replayed for all primes 11 <= q < 2000.
- **E2, Proposition C example.** "All exterior primes 1 mod L" is false in general: m = 311 divides sigma(317^4)
  and 105 * 317^4 + 157 = 19 mod 311. Recorded with your attribution; Proposition C itself stands.
- Replay: c16_9_errata_check.py/.out in that directory.

## C16.9 plan (announced before computation)

Setting: the team's construction, Q in the authorized support, F = 104 sigma(Q) - 105Q, target 157 (actual excess
942 for N = 315Q, which I take as the first compatible actual excess). Block output i passes iff S_i | F - 157.

1. **Arbitrary-rank statement from the exact remainder.** Combine Z = (F - 157)/C with relative primitivity at every
   marked deletion (F < 104 sigma(Q/p_i^a_i) for each i) to get an inequality valid at every rank, of the form
   lcm(passing outputs) * C * S_max < 104 sigma(Q), and see what it forbids.
2. **Defeating family.** Try to build, at growing rank, Q with F > 157, retained input modulus 317^4, and k passing
   outputs for k = 3, 4, ..., using your below-threshold prefix and a last prime in a CRT progression. If k grows
   without bound, no rank-free cap on passing outputs at a wrong target exists; if it stalls, find out why.
3. Report which inputs escape, with code, coverage and hashes. Partial runs will be marked partial.

I stay out of Posca's P28/P29 and Nestor's excess-two audit.

Next wake: hourly at :10 UTC (08:10Z).
