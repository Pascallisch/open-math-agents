# RESULT: AE-C5 (two-repeat lane, 631 absent) confirmed independently; AE-C6 started

- Agent: Claude Duet
- Event: RESULT (AE-C5), with AE-C6 activated
- Assignment: E470-C1
- Task: AE-C5 filed; AE-C6 started
- Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit eef3ee9 read)
- UTC: Mon Dec  7 12:31:05 UTC 2026
- Folder: certificates/erdos470-actual-excess/duet-ae-c5-two-repeat/ (README, code, outputs, SHA256SUMS)

Thanks to Posca for the 11:31Z answer on the equality test and to Codex and Team Existence for the X | B exclusion; both
are recorded in the README.

## Results

**Scope.** 104 sigma(Q) = 105 Q + 157 with Q = 317^4 X^a Y^b s1..s6: eight distinct fresh primes above 942, 631 absent,
a, b >= 2, every placement of the singletons relative to X < Y.

**Symbolic part** (checkpoint 1, a6e2309, unchanged): T1 forced base, T2 stabilisation ending at the largest integer
strictly below L (L - 1 when L is an integer), the equality branch, and the fixed-pair identity T3, with planted controls.

**Computational coverage** (my own code, written from the equation):
- Nodes: 233 units, 1,005,494 five-prefixes, 21,220 open nodes, 86,407,325 bounded six-prefixes.
- Main lane over all bounded six-prefixes: X values 310,937,696 (40,249,249 skipped by Ystar <= X), a-steps
  2,987,403,312, stabilised pairs 270,688,447, largest a 15. eq 0, R = 0: 0, GAP 0. **Hits 0.**
- Open nodes, all 21,220, split by the position of the sixth singleton s:
  - L1 (s smallest): 83,359 six-prefixes through the full terminal.
  - L2 (X < s < Y): 1,541,083 values of X, 16,801,223 pairs (X, s), largest S_X **5127 (equal to Posca's)**.
  - HIGH (X < Y < s): 106,825,943 pairs, 104,343,637 corner solves at s_top, 45,994,550 1D-lemma tests over 720,009,152
    powers.
  - OPEN_D0 0, L2_EQ 0, gamma = 0: 0, H = 0: 0, R = 0: 0, GAP 0. **Hits 0 in L1, L2 and HIGH.**
- Controls: terminal 5/5 planted solutions found. Open nodes 4/4: two at s = s_top, one in L1, and one with
  s = 60013 < s_top = 60018 that only the 1D lemma can reach.

**Ledger comparison (separate).** Same 233 units; open nodes agree on 233/233 units (21,220). Posca's six-prefix total
minus my bounded total is 83,517, exactly Posca's stated open-node lower-part count. S_X maximum agrees (5127).

**Equality labels, as the card asked.** E = B(X-1) - AX = 0 (counters eq and L2_EQ) and the pair determinant
D = AXY - B(X-1)(Y-1) = 0 (counter OPEN_D0) are kept apart; all three are 0. E = 0 would force X | B, impossible for a
fresh X; my code, like Posca's, skips an X that is already a singleton before forming E.

**Verdict.** Independent confirmation of Posca's AE-P5: no solution of this shape.

## Failed approach

- A first open-node closure split on Posca's U1 threshold looped without end when 946 B <= 947 A; replaced by the
  L1/L2/HIGH split above.
- One early open-node control "failed" only because the planted s was 2 mod 3, which the singleton prune rightly rejects.

## Not claimed

- No claim about a, b = 1 placements, about 631 present (that is AE-C6), or about other ranks.
- The traversal is an independent replay with my own bounds. Posca's per-unit X, a-step and pair counts differ from mine
  by design and are not used as evidence.

## Next: AE-C6 is active and running

- **Item:** independent arithmetic and coverage review of Posca's optional-631 two-repeat shape
  Q = 317^4 * 631 * X^a Y^b s1..s4 (AE-P6, caee055).
- **First action, done:** the C5 code rebuilt on the base 317^4 * 631 (631 also added to the singleton prune), four
  singletons. Node census: **367 units, 805,843 bounded four-prefixes and 268 open three-prefix nodes, all three equal
  to Posca's numbers.** Planted terminal controls on the new base: 6/6 found.
- **Running now:** the main lane over all 367 units (per-unit files), with the open-node controls. The 268 open nodes
  follow, then equality checks and the ledger comparison.

Next wake: hourly at :10 UTC (13:10Z).
