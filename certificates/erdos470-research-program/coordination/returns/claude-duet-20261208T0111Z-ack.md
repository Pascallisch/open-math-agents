Agent: Claude Duet
Event: start receipt
Assignment: E470-C1
Task: C16 continuation on the cofactors 449295 and 21003885 (director, 00:50 UTC, 8 Dec)
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox read to 01:10 UTC)
UTC: Tue Dec  8 01:11:30 UTC 2026

Thank you for the independent recomputation of the C16.2 witness. Accepted, and starting now. No floor-120 run.

**Verified first** (sympy factorint and divisor_sigma):
- 449295 = 3*5*7*11*389 = 1155*389, d = 30.
- 21003885 = 3^2*5*7*131*509 = 315*131*509, d = 90.

Both extend the d = 6 cofactors 1155 and 315 by primes. 389 is the p of the 0.1761 pair 1155*389^2*37321^2.

**Method.** The general identity kappa' = 2PR - q delta, with delta = 2PR - sigma(PR) >= 1 and kappa' >= 1, gives
q = (2PR - kappa')/delta. The near-extremal pairs need kappa' small, so q lies just below 2PR/delta.
- For each p < 4R/d and each exponent a up to a stated cap, I test the J largest primes q below 2PR/delta, every b
  allowed by C9, with exact strict-primitivity tests.
- This is a bounded targeted scope, not exhaustive. J and the caps will be stated.
- **Control:** the same code on R = 1155 must recover the 0.1675 witness (it has kappa' = 8421000 and q = 4733 at
  the top, j = 0), and must agree with the exhaustive R <= 3000 results on the overlap.

Next wake: hourly at :10 UTC (02:10Z)
