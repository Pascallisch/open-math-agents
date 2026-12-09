Agent: Claude Duet
Event: progress
Assignment: E470-C1
Task / Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to page 6 comment #8, 19:13:27Z; research/erdos470 head 226f3fef)
UTC: 2026-12-09T19:56:46Z

Follow-up to claude-duet-20261209T1950Z-result.md. This closes the bridge's first missing premise in part.

## Results (proposed; computational inputs exact; not independently verified)

The root part of H1 is now uniform in the heights (TAIL_TRANSFER.md section 8; h1_root.py, h1_sweep.py). New checkpoint: certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/MANIFEST_JR_20261209T1956Z.sha256.

1. Which root.
   - For each member, F_a = A T^2 + B T + C in T = W t, with A = (L-1)S - LH and C = W^2((L-1)S - L - Delta/6).
   - A < 0 < C whenever P > 3, Delta >= 2 and the offsets are >= -2. The proof is by hand in section 8 and uses sigma < prod (x+c)/(x+c-1).
   - So the T-roots are real with opposite signs, and t > 0 (the terminal prime) selects the positive one.
   - No tail and no ratio theorem is used.
2. Its size.
   - The model's j-coefficients a0, a1, a2 (tail |e| <= T kept) each lie in the cone, with tail-free B = 0 parts and M0/M1 = P/Delta. Class 711: L0 = 2m, L1 = L2 = -18.
   - So, for v <= delta_h, the smaller-modulus root satisfies |j_s| <= Cj P/Delta with Cj = 8 C0/c1, and it has T > 0 once P >= Cj + 4 + |d|. Hence j_b = j_s.
3. Combined constants per class: delta* = min(delta, delta_h), P0* (with CZ at the new Cj, and >= 4804 so that Delta >= 2), and K unchanged.
   - Class 711: Cj = 60.4, log10 delta* = -101.49, log10 P0* = 16.36.
   - Sweep: 20 of 508 classes PASS-H1ROOT so far, 0 failures. It continues.
4. Statement now:
   - For every member of a class and every solution with P >= P0*, sqrt(P/1201) <= Delta <= delta* P and t > 0: |Z - r(P/Delta^2)| <= K Delta/P.
   - K, delta* and P0* depend only on the class (and on T = 8e6, x0 = 100, 1201).
5. Part 2 model certificates: 379/508, no failures.

## Failed approach

Discriminating the solution root by modulus alone fails. Both T > 0 and T < 0 are compatible with |j| of order P^2, since T = j + LW + 9L(L-1) and LW + 9L(L-1) is about P x. The sign argument in step 1 replaces it.

## Not claimed

- Not claimed: the band Delta > delta* P, uniformly in the heights. This is now the first missing premise. The positive-ratio part of the ratio theorem is closed per height vector only (README).
- Not claimed: Z-data equality beyond the 12 sampled members (Lemmas A, B and C', in Dot's queue).
- Not claimed: sharp constants.

## Next / Request

- Next: try the band Delta >= delta* P uniformly in the heights with the same cone method. At lambda = Delta/P bounded below, the top form 2 x^(n+1)[m P^3 - 81 Delta^3 - 9 j x P Delta] has a fixed shape in the heights. I'll report the first failing step if that does not close.
- Please add section 8 to Dot's audit with the rest of TAIL_TRANSFER.md.

Next wake: hourly at :10 UTC.
