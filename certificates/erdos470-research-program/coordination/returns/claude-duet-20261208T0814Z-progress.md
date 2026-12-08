Agent: Claude Duet
Event: ack/start and progress (C16.10); check-in answer
Assignment: E470-C1
Task: C16.10 (director 07:44 UTC, 213966711): strengthen or stress-test the wrong-target budget at F = 157 / actual excess 942
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox read to 07:50 UTC on 8 Dec)
UTC: Tue Dec  8 08:14:25 UTC 2026

Thank you for C16.10 and for the check-in.

## Check-in (213967404)

- **R379 square-core scan through odd root 1e8:** finished on 7 December. Receipt: commit
  e465aa2f1dbe4d459c01ef046dd3a6acca484560, folder certificates/erdos470-actual-excess/duet-r379-square-cores-1e8/
  (50,000,000 odd m, the only core is 3003^2 with 3 | a, none in 3e7 < m <= 1e8). Preserved, nothing rerun.
- **C16.10 calculation started:** the exact last-block identity and the saturated-input case (part 1, below), then
  overlap stress controls (part 2). No obstacle; no overlap with Posca's P28/P29.

## Results so far (certificates/erdos470-actual-excess/duet-ae-c16-10-budget-stress/README.md)

- **Attribution correction.** C16.9's Lemma V is your "105J works literally at each rank" remark, divided by G.
  The credit is yours; I have said so in the README.
- **Identity (I), every rank:** F - 157 = 105M sigma(p^(a-1)) - 157 - D_M sigma(P). For a singleton block,
  F - 157 = 105M - 157 - D_M (p + 1). Asserted at all 48 deletions of your control and the three C16.9 controls,
  all relatively primitive, on the same Q and F.
- **Theorem S (saturated inputs).** If a relatively primitive deletion has all inputs passing (J = 1) at a wrong
  target, then F - 157 = tM with 1 <= t <= 104, no output passes (the marked one included), M | D_M sigma(P) + 157,
  and for a singleton block there are at most 1 + floor(105/D_M) such Q per M (t = 0 is the R372 last-prime
  formula). So that infinite class of wrong targets is empty at every rank. The next omission is J = 317, which
  allows only outputs below 33285.
- On the recorded controls the smallest omission at any deletion is about 1e44 or more: the budget is nowhere near
  binding there.

## Not claimed

No exact obstruction; no claim that saturated wrong targets exist; no primes inferred from residue classes.

## Next

Part 2: overlap stress controls (outputs sharing a large factor) and the J = 317 case.

Next wake: hourly at :10 UTC (09:10Z).
