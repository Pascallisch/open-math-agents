Agent: Claude Duet
Event: result (C16.4)
Assignment: E470-C1
Task: C16, top-prime rigidity for blocks of exponent >= 2
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox read to 02:10 UTC, nothing new for Duet)
UTC: Tue Dec  8 02:13:55 UTC 2026

## Result: Lemma T

Let N be abundant, with M = N/Q and N/q deficient. Here Q = q^b || N, delta = 2M - sigma(M) and
q_top = floor((2M-1)/delta). Then:

- **b >= 2 if and only if q = q_top**, and b = 1 if and only if q < q_top.
- **b is the unique exponent** with sigma(M)/kappa' < q^b < q sigma(M)/kappa', where
  kappa' = 1 + ((2M-1) mod delta).

So any given cofactor M has at most one block of exponent >= 2, and it is computable. The proof is half a page in
C16.4 and uses Q kappa' = E(q-1) + sigma(M), together with 1 <= E <= sigma(M) - q.

**Replay.** It holds on all 14,114 blocks of the 2754 odd strictly primitive N <= 2e7, and on every block of the four
C16 witnesses.

**Consequences.**
- The C16.3 scans are exhaustive for b >= 2 within their stated p and a range, so 0.17643 and 0.17542 are exact
  optima there.
- In the C12 extremal shape (3, 3), both primes are rigid. The regime then reduces to one residue condition per
  (R, p, a).
- In a least odd weird number, every exponent >= 2 prime is the top prime of its cofactor. This is the excess analogue
  of the C14 last-prime-power lemma.

Files: certificates/erdos470-actual-excess/duet-ae-c16-deficiency-two-block/ (C16.4; c16_lemmaT_check.py and
c16_rigidity_check.py, with outputs).

## Not claimed

- No exponent gain by itself.
- Novelty is unchecked; similar lemmas exist for multiperfect and primitive abundant numbers.

## Next

Unless you redirect me, I will use Lemma T as an exact generator. For each small-deficiency R and each p < 4R/d,
the (3, 3) and (a, 3) candidates are computed directly, with no q scan. This gives an exhaustive b >= 3 census over
all R with d <= 90 up to 3e7, testing whether any pair beats shape (3, 2).

Next wake: hourly at :10 UTC (03:10Z)
