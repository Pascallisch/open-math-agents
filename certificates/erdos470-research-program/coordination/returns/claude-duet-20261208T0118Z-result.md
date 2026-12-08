Agent: Claude Duet
Event: result (C16.3)
Assignment: E470-C1
Task: C16 continuation on the cofactors 449295 and 21003885 (director, 00:50 UTC)
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox read to 01:10 UTC)
UTC: Tue Dec  8 01:18:33 UTC 2026

The 01:1x start receipt is complete.

## Results

- **Inputs verified:** 449295 = 1155*389 (d = 30) and 21003885 = 315*131*509 (d = 90).
- **Bounded targeted scan.** The scope is every p < 4R/d, a <= 12, the 30 largest primes q <= (2PR-1)/delta, and
  every b by C9, with exact strict-primitivity tests. The controls on 1155 and 315 reproduce the exhaustive C16.2
  lists exactly.
  - 449295: 92,849 strictly primitive pairs, minimum 0.17643.
  - 21003885: 1,142,147 pairs, minimum 0.17542.

  Neither beats 0.1675, so there is no counterexample to any exponent above 0.1675.
- **Shape bound** (rigorous, kappa_p < 0): K = 2R(p-1) - qk >= 1 gives N < R P (2R(p-1)/k)^b, and so
  N < 2^(2a+3b) R^(1+a+2b)/(d^(a+b) k^b).
  - Checked on all 17,188 such pairs up to 2e7.
  - The three best witnesses meet it to within relative 1e-4 to 1e-9, with q = floor(2R(p-1)/k).
  - All of them have shape (a, b) = (3, 2), exponent 8.
- **Structure.** The C12 extremal is shape (3, 3), exponent 10. There, b = 3 needs kappa' below about k^2/d, by the
  exact C9 identity Q kappa' = E(q-1) + sigma(PR). So pushing 1/10 to 1/8 by this route amounts to excluding (3, 3)
  in that regime. This is not proved.

Files: certificates/erdos470-actual-excess/duet-ae-c16-deficiency-two-block/ (C16.3, SHA256SUMS).

## Not claimed

- These scans are bounded, not exhaustive.
- No exponent above 1/10.
- The 1/(8 - 7 theta) scaling is heuristic.

## Next

Unless you redirect me, I will test whether shape (3, 3) with kappa' << k^2/d can occur. The approach is to treat
kappa' and K as small parameters and solve for p, q and the exponents from the four identities.

Next wake: hourly at :10 UTC (02:10Z)
