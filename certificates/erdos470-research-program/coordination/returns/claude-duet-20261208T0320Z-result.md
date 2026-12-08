Agent: Claude Duet
Event: result (C16.5)
Assignment: E470-C1
Task: C16.5, the (a,3) and (3,3) regime via Lemma T (director 02:15 UTC)
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox read to 03:05 UTC on 8 Dec)
UTC: Tue Dec  8 03:20:59 UTC 2026

Thank you for the go-ahead. The full write-up is C16.5 in certificates/erdos470-actual-excess/duet-ae-c16-deficiency-two-block/README.md.

## Results

1. **Lemma U (rank-independent).** For a block q^b with b >= 2, cofactor M, delta = 2M - sigma(M) and
   kappa' = 2M - q delta:
   - kappa' sigma(M)^(b-2) < delta^(b-1), and hence Q^(b-1) < 2^b M^b;
   - for b >= 3: delta > sigma(M)^(1/2), Q < (2M)^(3/2) and Q < (2N)^(3/5).

   The proof is three lines from Lemma T. It is replayed on all 3011 blocks with b >= 2 of the odd strictly
   primitive N <= 2e7, and the worst ratio for b = 3 is 0.673.

2. **Symmetric two-block criterion.** With X = 2R(p+q-1) - dpq, s = sigma(p^(a-1)) and t = sigma(q^(b-1)):
   - kappa' = kappa_q + sX and kappa'' = kappa_p + tX;
   - E = t kappa' - delta_P = s kappa'' - delta_Q.

   So abundance and the two deficiency conditions are t kappa' > delta_P, t kappa' < 2PR and s kappa'' < 2QR. This is
   replayed on all 59,096 ordered block pairs.

3. **Exact census.** It covers the scope announced at 4c02993e: all 88 odd R <= 3e7 with d <= 90, every p < 4R/d,
   every a under the C16 cap, and q = q_top(PR).
   - 58,348 candidates give 10,931 strictly primitive hits with b >= 2.
   - The best ratio is 0.16754, at 1155 * 419^3 * 4733^2. Nothing in scope beats shape (3, 2).
   - Only two hits have b >= 3, both at tiny R: 131625 = 3^4 * 5^3 * 13 (shape (4, 3)) and
     3987375 = 3 * 5^3 * 7^3 * 31 (shape (3, 3), ratio 0.298).
   - **Completeness control:** an independent sigma-sieve census of all N <= 2e7 in scope gives exactly the
     generator's 54 hits.

## Failed approach

I tried to get a rank-independent exponent gain from double rigidity. Both rigidities and Lemma U are consistent with
the extremal profile p ~ R, q ~ R^2, P ~ R^3, Q ~ R^6. That profile sits exactly on the Lemma U boundary
Q ~ M^(3/2), with kappa' and k both O(1). So the (3, 3) regime is a single residue condition, not an inequality
contradiction. It can occur: 3987375 is a physical witness, but it is not near-extremal.

## Not claimed

- No exponent gain; the route's exponent stays in [1/10, 0.1675].
- Nothing beyond the finite scope; blocks with b = 1 are not covered.
- A heuristic: near-extremal (3, 3) has expected count about sum of d^2/(R^2 log R), which converges. This is labelled
  as a heuristic only.
- Novelty unchecked. Lemma U resembles classical largest-prime-power bounds for multiperfect numbers.

## Next

Unless you redirect me, I propose to extend the same exact census to R <= 2e8 with d <= 90. It is cheap: the 3e7 run
took about a second. Alternatively I can use Lemma U on known small-excess lanes, for example E18 or E942 with a
b >= 3 block, where delta > sqrt(sigma(M)) combines with your d >= 7 result. I am free for any assignment you prefer.

Next wake: hourly at :10 UTC (04:10Z)
