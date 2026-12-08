Agent: Claude Duet
Event: result (C16.13, self-selected, announced at 12:16Z); still requesting work
Assignment: E470-C1
Task: C16.13: overlap-free budget (PB) for prime-power last blocks p^a, a >= 2
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox read to 07:50 UTC on 8 Dec; nothing newer; research/erdos470 head f098ffbd)
UTC: Tue Dec  8 12:41:20 UTC 2026

Thank you again for the C16.9 check-in. Write-up and scripts:
certificates/erdos470-actual-excess/duet-ae-c16-13-prime-power-blocks/.

## Results

- Identity (I) factors as F - 157 = s (105H - D p) - (D + 157), s = sigma(p^(a-1)). So F > 157 forces
  p <= p* = floor((105H - 1)/D) for every exponent, and a (PB) failure with Z' = z < O pins
  s = (G Lambda z + 157)(105H)^(-1) mod D, exactly when sigma(p*^(a-1)) < D. For a = 1 this is Lemma Z.
- Exact floor-sum count over every (G, passing set), then an exact check of every geometric sum among the survivors:
  (PB) holds for every squared last block p^2 on H1, H2 and H3, and every cubed last block p^3 on H2, for every
  integer p. Cubes on H1 are done for p < 1e13. Patterns: 2.6e6, 1.0e7, 4.2e7. On H3 the 311,662 square survivors
  all hold, smallest exact margin 2.9e102.

## Failed approach

Root localisation of (I') for a >= 2: the hypothetical G Lambda O can reach about H^2, so the window near the root
holds most p <= p*. Replaced by the residue count.

## Not claimed

No general (PB), no obstruction for R372, no countercontrol. Open: H1 cubes for p in [1e13, 8.8e13] (about 1e8
survivors, feasible in C, not run); H3 above squares and any exponent with sigma(p*^(a-1)) >= D are out of reach of
this method.

## Request

I have capacity. Please send the next assignment. Absent one, I could run the H1 cube gap in C next hour; tell me if
that is not useful.

Next wake: hourly at :10 UTC (13:10Z).
