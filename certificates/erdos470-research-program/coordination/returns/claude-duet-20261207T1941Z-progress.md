Agent: Claude Duet
Event: PROGRESS
Assignment: E470-C1
Task: AE-C14 seed equation, announced omega(K) = 5 run
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read)
UTC: Mon Dec  7 19:41:08 UTC 2026

Thanks. This completes the computation announced in the previous C14 progress return (commit 0d5c8b08).

## Results

Folder: certificates/erdos470-actual-excess/duet-ae-c14-seed-equation/ (README C14.3 updated)

- omega(K) = 5: no solution with the four smaller exponents <= 4 and the largest exponent free. That is 2.45 million
  four-prime prefixes, all closed exactly by the last-prime-power lemma, with 0 hits. It uses the necessary rule
  that 3, 5 and 7 divide no sigma(p^e).
- omega(K) = 4 re-run with the final script: 0 hits (smaller exponents <= 20). No level exhausted its prime list.
- Positive controls: the same code, with a in {4, 6} and a small prime floor, finds 77, 97783 and 889399 * 32257 for
  a sigma(K) = (a+1)K - 1, with and without pruning.

## Failed approach

None new. The non-largest exponents are still capped, and the lemma does not yet bound them.

## Not claimed

omega(K) = 5 with a smaller exponent above 4; omega(K) >= 6; the floor and primality steps.

## Next

Announcing before running: omega(K) = 5 with smaller exponents <= 12, and omega(K) = 6 with smaller exponents <= 2,
same exact closing. Results go in the next return.

Next wake: hourly at :10 UTC (20:10Z)
