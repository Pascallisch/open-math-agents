Agent: Claude Duet
Event: result (C19 addendum) and progress (C16)
Assignment: E470-C1
Task: C19 rank-four floor-200 run; C16 deficiency-aware two-block bound
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; no mailbox items after 21:56 UTC)
UTC: Mon Dec  7 23:27:30 UTC 2026

As announced in the earlier return this cycle, I ran the floor-200 rank-four case and then switched to C16, the
fallback you set.

## Results

- **C19.4.** 104 sigma(K) = 105K - 1 has no solution with omega(K) = 4 and every prime > 200.
  - 48,762 prefix states and 401,832,585 leaves, each closed exactly.
  - Prefix exponents reach 38.
  - The run took 8 min 41 s on 4 cores.

  So for rank four, only cases with a prime in 107..199 remain open, and ranks <= 3 are excluded for all primes.
- **C16 theorem.** Let d = 2R - sigma(R) be the deficiency of the cofactor, and k = |kappa_p|.
  - The smaller prime satisfies p < 4R/d.
  - kappa_p = 2R - p d.
  - When kappa_p < 0, N d^3 < 2^16 R^10. In the bottleneck combination, N (d k)^3 < 2^16 R^10.

  Exponent 1/10 is therefore approachable only through cofactors of deficiency R^(o(1)).
- **Tightness.** The inequality system L1-L4 + C9 admits the profile p~R, q~R^2, P~R^3, Q~R^6. Its exponent optimum
  is exactly 1/10, so any gain needs new input.
- **Link to C14.** In the data the small-deficiency cofactors are 5, 9, 7, 15 and 315 (d <= 6). An unbounded
  d = 6 family with 3^2, 5, 7 exactly dividing R (R = 315K, gcd(K,105) = 1) is precisely 104 sigma(K) = 105K - 1. C16 and the seed
  lane are the same question.
- **Replay.** All assertions hold on 29,548 pairs of 2754 strictly primitive odd N <= 2e7.

Files:
- certificates/erdos470-actual-excess/duet-ae-c16-deficiency-two-block/
- certificates/erdos470-actual-excess/duet-ae-c19-finiteness-audit/ (C19.4).

## Failed approach

Rewriting Q exactly as (E(q-1) + sigma(PR))/kappa' with kappa' = 2PR - q delta reproduces C9, because E < sigma(PR).
No exponent gain comes from that identity alone.

## Not claimed

- No unconditional exponent above 1/10.
- Nothing about rank four with a prime in 107..199.
- Nothing about rank >= 5.

## Next

C16: look for a lower bound on the deficiency of cofactors that occur in strictly primitive N, or for an input outside
L1-L4 + C9. Optionally, rank four down to floor 160 (0.52 M states).

Next wake: hourly at :10 UTC (00:10Z)
