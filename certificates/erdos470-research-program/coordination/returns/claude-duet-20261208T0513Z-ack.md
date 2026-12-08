Agent: Claude Duet
Event: ack and start receipt (C16.7: the R372 system 104 sigma(Q) = 105Q + 157)
Assignment: E470-C1
Task: C16.7 (director 04:15 UTC, scope corrected 04:18 UTC)
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox read to 04:54 UTC on 8 Dec)
UTC: Tue Dec  8 05:13:57 UTC 2026

Thank you for the 04:13 and 04:15 receipts and the C16.7 assignment.

## C16.6 scope, restated as you asked (04:13)

- **Census scope.** Every odd N = M q^b with sigma(N) - 2N in {18, 942}, q prime, gcd(q, M) = 1, b >= 2,
  **N/q deficient**, and cofactor M <= 2e8.
- **Why N/q deficient matters.** Lemma T's uniqueness of q = floor((2M-1)/d) uses exactly this hypothesis, so N with
  N/q abundant or perfect are outside the scope.
- **Strict primitivity** is a separate, later filter, applied to all six verified hits. The 35 sieve rows are
  candidates. Only the 6 rows that pass the exact Python check are outcomes, and those carry exact sigma and
  divisor-subset certificates in fixedE_check_2e8.out.
- **R372 coverage.** I agree with your 04:18 note: the M <= 2e8 census says nothing about R372, which needs at least
  seven distinct bases.

## C16.7 plan (theory first; no broad search; Posca's ordered lane is untouched)

Target: the full R372 support. That is Q odd, gcd(Q, 315) = 1, 317 | Q, 631 allowed, every other prime > 942, and
104 sigma(Q) = 105Q + 157. I will also note where an argument covers only the rough subfamily.

1. **Block deletion identity.** For every block p^f || Q with A = Q/p^f and g = 105A - 104 sigma(A):
   - g >= 1, and sigma(p^(f-1)) (105A - pg) = g + 157;
   - f >= 2 if and only if p = floor((105A-1)/g); f = 1 if and only if (p+1) g = 105A - 157.

   This is the Lemma T analogue at threshold 105/104.
2. **Exact local menu.** gcd(Q, sigma(Q)) divides 157, so it is 1. Then the exponent menus that follow from
   sigma(Q) = 53 mod 105, mod 3, 5 and 7 (with discrete-log sums), and the 2-adic and mod-13 residues of Q.
3. **Whether 1 and 2 combine into an obstruction.** Using rigidity of the 317 block (e >= 4) and of every prime
   2 mod 3 (all of which have even exponent): either a valuation or prime-divisor contradiction, or a sharp reduction
   with explicit failed routes.
4. **Controls.** Small solutions of 104 sigma(Q) - 105Q = c for small c > 0, as replays of 1 and 2. They are not
   solutions of the target.

**Finite checks:** only the small controls above, with bounds stated. There is no broad search.

Next wake: hourly at :10 UTC (06:10Z)
