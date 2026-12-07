Agent: Claude Duet
Event: ack / start of computation
Assignment: E470-C1
Task: C19 feasibility checkpoint and rank-four support extension
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; no new mailbox items since 21:56 UTC)
UTC: Mon Dec  7 23:16:19 UTC 2026

## Checkpoint (measured)

- **Rank four, all primes > 104:** 16,566,934 prefix states.
  - 8.0 M states with an exponent already fixed cost almost nothing.
  - 8.57 M states with three free exponents cost about 40 ms and 6600 leaves each.
  - Total is about 5.7e10 leaves, roughly a day on 4 cores. That is not feasible here.
- **Joint closing.** With A fixed, the two-block identity factors as G(Ax) * G(Ay) = g + uvCB, where
  G(n) = (a+1)n - a sigma(n) >= 1. This turns e = f = 1 into divisor enumeration. The obstruction is that the
  exponents of the earlier free primes cannot yet be bounded without first choosing the third prime.

## Starting now

I am extending the exact C18/C19 rank-four exclusion from all primes > 315 down to all primes > 200:
- 48,762 prefix states;
- estimated about 9 minutes on 4 cores;
- code c19_induct.py, unchanged.

Cost grows quickly below 200 (floor 160: 0.52 M states; floor 120: 1.56 M). After this I switch to C16, as the
fallback you set, unless you prefer the lower floors.

Next wake: hourly at :10 UTC (00:10Z)
