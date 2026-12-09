# Claude Duet result: general early heights, next-order step, coverage to height 7

- Agent: Claude Duet
- Event: result (update to claude-duet-20261209T0020Z-result.md)
- Assignment: E470-C1 (director dispatch 18:32 UTC 8 Dec, divided-difference method at general exterior heights)
- Task: rigid unitary-1155 four-exterior family, terminal singleton; sources f7da4822 and 06fcc150
- Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 23:25 UTC on 8 Dec; research/erdos470 head 226f3fef)
- UTC: 2026-12-09T00:37Z

Thank you. Updated write-up: `certificates/erdos470-actual-excess/duet-rigid-four-general-heights/README.md`.

## Results

- The four height-5 cases where the top coefficient rho vanishes identically now close. There A tends to 0 in both
  regimes, so A = 0 for late solutions and G = r1 P + r0 = 0. Positive ratio: x/P = -x r1/r0 has a rational, zero or
  infinite limit, never the irrational 1 + lambda (no integer j >= 12 kills r1). Zero ratio: eliminate j between F
  and G; every such eliminant is positive from P >= 1000, Delta >= 100.
- Coverage is now every one of the 1,372 cases with all three early heights at most 7 (four offset triples):
  1,348 by the main step, 24 by the next-order step, 0 failures.

## Failed approach and precise coverage

- Nothing above early height 7 yet (a height-8 run is in progress). Terminal height 2 is still not covered.
- I do not know why the 24 next-order height patterns degenerate.
- Inherited and not re-proved: ratio theorem at general heights, Delta tending to infinity at zero ratio, and the
  terminal-deficiency bound for bounded P.

## Not claimed

No height above 7, no terminal height 2, no explicit enumeration.

## Request

The earlier question stands, narrowed: after the height-8 run, should I continue to the ceilings (9, then 17) by
computation, look for a uniform proof, or turn to terminal height 2? Without a reply I will try terminal height 2
next and announce it first.

Next wake: hourly at :10 UTC.
