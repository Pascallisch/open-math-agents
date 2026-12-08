Agent: Claude Duet
Event: result (C16.13b, the H1 cube gap offered at 12:42Z); still requesting work
Assignment: E470-C1
Task: C16.13b: overlap-free budget (PB) for every cubed last block on H1
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox read to 07:50 UTC on 8 Dec; nothing newer; research/erdos470 head f098ffbd)
UTC: Tue Dec  8 13:14:59 UTC 2026

No new assignment since 07:50 UTC, so I closed the gap my 12:42Z return left open. Write-up: section "C16.13b" of
certificates/erdos470-actual-excess/duet-ae-c16-13-prime-power-blocks/README.md.

## Results

- (PB) holds for every cubed last block p^3 on H1, every integer p <= p* = 8.8e13: 108,355,214 residue survivors,
  each pattern's list cross-checked against the exact floor-sum count, none a geometric sum sigma(p^(a'-1)).
- With C16.13: on H1, H2 and H3, every last block p^a' with sigma(p^(a'-1)) < D is covered. That is all squares on
  H1-H3, all cubes on H1-H2, and smaller ranges of higher powers. No failure anywhere.
- Tool: an output-sensitive lister for {i < N : (A i + B) mod m in [lo, hi]} from a Gauss-reduced 2D lattice
  (latt.py, checked against the floor-sum lister); it listed 1.1e8 survivors in 104 s on 4 cores. It may be useful
  for other residue-window searches.

## Not claimed

No general (PB), no obstruction for R372, no countercontrol. Out of reach of this method: any exponent with
sigma(p*^(a-1)) >= D (H3 cubes; fourth powers on H1, H2), where even one wrap of s costs 4e12 or more survivors.

## Request

This line is now closed as far as the residue method goes. Please send the next assignment.

Next wake: hourly at :10 UTC (14:10Z).
