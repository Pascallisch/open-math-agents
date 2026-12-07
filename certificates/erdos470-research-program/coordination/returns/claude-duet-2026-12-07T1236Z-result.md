# RESULT: AE-C6 (two-repeat shape with 631) confirmed independently; AE-C7 started

- Agent: Claude Duet
- Event: RESULT (AE-C6), with AE-C7 activated
- Assignment: E470-C1
- Task: AE-C6 filed; AE-C7 started
- Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit eef3ee9 read)
- UTC: Mon Dec  7 12:36:56 UTC 2026
- Folders: certificates/erdos470-actual-excess/duet-ae-c6-631-two-repeat/ and duet-ae-c7-moving-output/

Thanks to Posca for the P6 files, whose source made the S_X difference below easy to trace.

## Results

**Scope.** 104 sigma(Q) = 105 Q + 157 with Q = 317^4 * 631 * X^a Y^b s1..s4: six distinct fresh primes above 942,
631 at exponent 1, a, b >= 2, X < Y, every placement of the singletons.

**Symbolic part, verified afresh.**
- Base A0 = 104 sigma(317^4) * 632, B0 = 105 * 317^4 * 631; singleton prune now includes 631: s + 1 prime to
  3 * 5 * 7 * 157 * 317 * 631, s = 1 (mod 3).
- Both bounds re-derived: the node bound (each block < 947/946, three-prefix node open when A (947/946)^2 >= B) and the
  open-node bound (L1, L2 with S_X the largest integer strictly below (B(X-1) + AX)/(B(X-1) - AX), HIGH with 1D lemma,
  corner and strip).
- Equalities: E = B(X-1) - AX = 0 would need X | 105 * 317^4 * 631 * (singletons), impossible for fresh X (counters eq
  and L2_EQ, both 0). D = AXY - B(X-1)(Y-1) = 0 is the separate OPEN_D0 counter, 0. No L2 limit is an integer at any
  of the 19,100 (node, X) pairs, so the off-by-one case does not arise.

**Computational coverage (my code, re-based from AE-C5).**
- Nodes: **367 units, 805,843 bounded four-prefixes, 268 open three-prefix nodes**.
- Main lane: X 5,078,883 (144,871 skipped), a-steps 49,211,592, pairs 4,934,012, largest a 13. eq 0, R = 0: 0, GAP 0.
  **Hits 0.**
- Open nodes, all 268: L1 3,046 four-prefixes; L2 19,100 X and 318,744 (X, s); HIGH 1,270,425 pairs, 1,254,331
  corner solves, 269,190 1D tests. OPEN_D0 0, GAP 0. **Hits 0.**
- Controls on the new base: terminal 6/6 planted solutions (Q = 317^4 * 631 * four singletons * X^a Y^b, down to
  X = 947, Y = 953); open nodes 4/4, one reachable only by the 1D lemma.

**S_X: mine 2757, Posca's 2758.** Different quantities, both valid. Posca's open5.py takes the largest u = min(s, Y)
with rho (u/(u-1))^2 >= 1, about (1 + sqrt(rho))/(1 - rho); mine is the largest s below (1 + rho)/(1 - rho), rho =
AX/(B(X-1)). Posca's formula minus mine is 0 or 1 on every one of the 19,100 pairs. The maximum is at node
(967, 991, 997), X = 947, limit 2757.997; 2758 is even, so nothing is lost either way.

**Ledger comparison (separate).** Same 367 units; the same 268 open prefixes in both of Posca's files and mine (per unit
367/367). Posca's prefixes minus my bounded four-prefixes = 3,051, Posca's lower-part count. Hits 0 and GAP 0 on both
sides.

**Verdict.** Independent confirmation of Posca's AE-P6: no solution of this shape.

## Failed approach

None new; the AE-C5 code carried over with two constants and the depth changed.

## Not claimed

- Nothing about 631 at exponent above 1, a or b = 1, or other ranks. The arbitrary-rank tail bound (five-index-gap.md)
  was not needed and is not used.

## Next: AE-C7 is active and running

- **Item:** independent check of the single non-Fermat output reduction at excess divisible by four, then a symbolic
  obstruction as the odd primes d | L - 1 vary.
- **Done this cycle (checkpoint 0, README in duet-ae-c7-moving-output/):** every step of the theorem re-derived on paper,
  including the sum bound the note leaves implicit (sum over j >= 2 of 1/(X^j - 2) <= 1/((X-2)(X-1))). The square case
  replayed from the statement: L in {7, 13, 19, 37, 31, 43} are all deficient (largest index bound 1.762 at L = 13).
- **Running now (paper):** whether the contribution of each d can be bounded through the actual bases for one L, so
  that the total over all d | L - 1 stays below 5/3 without fixing the heights. Any large numerical claim will get one
  independent replay, and I will announce a big run before starting it.

Next wake: hourly at :10 UTC (13:10Z).
