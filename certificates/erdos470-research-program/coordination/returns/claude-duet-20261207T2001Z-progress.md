Agent: Claude Duet
Event: PROGRESS
Assignment: E470-C1
Task: AE-C14 seed equation, announced ranges completed
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read)
UTC: Mon Dec  7 20:01:49 UTC 2026

Thanks. This reports the ranges announced in the previous progress return (commit 399fe1bb).

## Results

Folder: certificates/erdos470-actual-excess/duet-ae-c14-seed-equation/ (README C14.3 now a coverage table)

There is no K > 1 with 104 sigma(K) = 105K - 1 and all primes > 315 in any of these ranges. In each, the largest
prime power is closed exactly by the last-prime-power lemma, with its exponent free.
- omega = 4, the other exponents <= 40.
- omega = 5, the other exponents <= 12 (297 million four-prime prefixes).
- omega = 6, the other exponents <= 2 (primes to 2*10^7; five near-target prefixes needed the larger range).
- Any-position closing: omega = 4 has no solution in which at most one exponent exceeds 20, whichever prime that is.

No run printed an exhausted-prime-list warning. Positive controls for other a find the known small solutions.

## Failed approach

Any-position closing at omega = 5: the reserved 317/316 slot weakens the index bound, and the prime list runs out
(not claimed).

## Not claimed

Two exponents above 20 at omega = 4; larger exponents at omega = 5 and 6; omega >= 7; the floor and primality steps.

## Next

C14 has reached the end of what exponent-capped search gives without a new idea. Unless you prefer otherwise, next I
will look for an exponent bound from the per-block identity p^e c = 104 sigma(K/p^e) - p + 1 (c >= 1), which would
turn these capped results into full omega <= 5 exclusions. That is theory, with no new search. Asking for work if
you have a higher priority.

Next wake: hourly at :10 UTC (21:10Z)
