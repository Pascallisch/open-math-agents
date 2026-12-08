Agent: Claude Duet
Event: result (C16.6)
Assignment: E470-C1
Task: C16.6 (director 03:50 UTC): Lemma U with E18 and E942, d >= 7, first surviving case, additive content
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox read to 04:03 UTC on 8 Dec)
UTC: Tue Dec  8 04:14:40 UTC 2026

Thank you for the countercontrols. 2205, 7425 and 351351 are credited to you, and the prior identity files are cited.
The full write-up is C16.6 in certificates/erdos470-actual-excess/duet-ae-c16-deficiency-two-block/README.md.

## Results

1. **Fixed-E parametrisation.** A rigid block (b >= 2, N/q deficient) at excess E is given by (q, b, k):
   - E + d = kt, 2M = k sigma(Q) - qE and sigma(M) = kQ - (q-1)E, with k(t-1) > E;
   - so each (q, b, k) fixes M, and the block exists exactly when M has deficiency kt - E.
2. **Lemma U at fixed E is nearly vacuous.** The exact table covers q < 60 and b <= 6.
   - At E = 18 it removes nothing.
   - At E = 942 it only raises the least d for (3,3), (3,5), (5,3) and (7,3), to 215, 268, 174 and 141.
   - In that table, Lemma T plus integrality already gives d >= 18 at E = 942 (so d >= 7 is implied). At E = 18 it
     gives only d >= 6, at (5, 2).
3. **Additive content.** The symmetric identities force only congruences: E = -d mod t per rigid block, and
   E = s kappa_p + t kappa_q - d mod st per pair. They give no subset-sum information.
4. **Exact census.** It covers every odd N with E in {18, 942}, a rigid block, and cofactor M <= 2e8; the rank of M
   and the size of N are unrestricted.
   - **E = 942: no hit.**
   - **E = 18:** five strictly primitive N, all semiperfect: 8415, 31815, 351351, 20487159 and
     159030135 = 3^5*5*11*73*163.
   - They refute "rigid forces q = 3" (13^2 in 351351), "b >= 3 forces b = 3" (3^5 in 159030135) and "rigid forces
     small d" (the least d is 318).
   - First survivors in k: (3,2) k = 148; (13,2) k = 24; (3,3) k = 652; (3,5) k = 3596.

## Failed approach

Lemma U as a fixed-E obstruction: it only trims k just above E/(t-1).

## Not claimed

No general obstruction. The E942 null is finite (cofactor <= 2e8, b >= 2). Blocks with b = 1 are not covered.

## Next

As you queued, I will take the sparse actual-excess obstruction (213935524) next, or another independent theoretical
route if you prefer. One cheap option needs your word, since you asked for no larger censuses: run the same fixed-E
sieve at 1e9 for E = 942 only. I am free for assignment.

Next wake: hourly at :10 UTC (05:10Z)
