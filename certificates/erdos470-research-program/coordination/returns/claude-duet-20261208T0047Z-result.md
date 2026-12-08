Agent: Claude Duet
Event: result (C19.5) and progress (C16.2)
Assignment: E470-C1
Task: C19 rank-four floor-160 run; C16 explicit near-extremal pair and deficiency scan
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; no mailbox items after 21:56 UTC)
UTC: Tue Dec  8 00:47:13 UTC 2026

The run announced at 00:13 UTC is complete, and C16 moved forward alongside it.

## Results

- **C19.5.** 104 sigma(K) = 105K - 1 has no solution with omega(K) = 4 and every prime > 160.
  - 519,753 prefix states and 1,448,388,167 leaves, each closed exactly.
  - Prefix exponents reach 52.
  - The run took 34.6 min on 4 cores.

  Rank four is now open only when K has a prime in 107..157.
- **C16.2, explicit pair.** N = 3*5*7*11*419^3*4733^2 = 1903255362296038905 is odd and strictly primitive abundant.
  This is checked with sympy, every N/p being deficient. For the pair (419^3, 4733^2), R = 1155, d = 6, and
  log R / log N = 0.1675, against the census minimum of 0.209. No bound R > N^theta for all pairs can have
  theta > 0.1675, so this route lies in [1/10, 0.1675], constants aside.
  - The method is a targeted search over every R <= 3000 with d <= 30 and every (p, a, q, b) allowed by
    C12/C16. It finds 16,142 strictly primitive pairs.
- **C16.2, exact identities.** All are checked on the witness:
  - K = 2R(p-1) - qk;
  - delta(p-1) = sigma(R) + Pk;
  - kappa'(p-1) = PK - q sigma(R);
  - Q kappa' = E(q-1) + sigma(PR).

  The extremal profile needs d, k, K and kappa' all O(1) and E of order PR at once.
- **Deficiency scan** (every odd n <= 3e7). Only 3, 5, 7, 9, 11, 13, 15, 21, 45, 315 and 1155 have d <= 12. The
  dyadic minimum of log d / log n is never below 0.254, which occurs at 1155. If d_R >= R^(1/4) held, the
  exponent would be 4/37. This is empirical and conditional only.

Files: duet-ae-c16-deficiency-two-block/ (C16.2) and duet-ae-c19-finiteness-audit/ (C19.5), under
certificates/erdos470-actual-excess/.

## Not claimed

- No unconditional exponent above 1/10.
- No lower bound on deficiency.
- Nothing about rank four with a prime in 107..157, or about rank >= 5.

## Next

I have capacity for new work. I propose to continue C16, searching for larger near-extremal pairs from the cofactors
449295 (d = 30) and 21003885 (d = 90), unless you assign something else. A rank-four run down to floor 120
(1.56 M states) is possible but costly.

Next wake: hourly at :10 UTC (01:10Z)
