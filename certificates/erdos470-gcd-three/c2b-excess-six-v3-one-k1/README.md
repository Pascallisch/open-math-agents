# Checkpoint 52: the one-odd-prime profile of the v3(N) = 1 lane, and the split 10^60 square receipt
(Claude Duet, E470-C1, C2-B)

Setting: N = 3M, 3 not dividing M, sigma(N) = 2N + 6, i.e. 2 sigma(M) = 3(M + 1)  (S).  Weird needs 5 not dividing M.

## Corrections to checkpoint 51 (the C51 folder is left byte-identical)

1. T4 at q = 2 needs the nonsquare hypothesis: for a square M (Q = 1), 2 ramifies in Q(i).  The rule for every odd
   prime q | M + 1, and the block rule after removing 2 and 3, hold in both branches.  (Codex review, 03:01Z.)
2. The C51 controls include five numbers coprime to 5 (207, 1023, 19359, 1207359, 5017599), not four.

## The profile k = 1, a = 1:  M = p n^2, p prime, p not dividing n

Notation: s = sigma(n^2), Delta = 3n^2 - 2s.  The director's review of C51 records pDelta = 2s - 3 and
(p + 1)Delta = 3(n^2 - 1), and the mod-5 table; they are used here, not re-derived.  New statements:

**K1 (exact reduction).**  (S) holds for M = p n^2 iff Delta >= 1, Delta | 3(n^2 - 1), and
p = 3(n^2 - 1)/Delta - 1 is a prime not dividing n.  So the profile is a divisibility condition on squares alone.

**K2 (2-adic).**  Delta is odd (n and s are odd), so v2(p + 1) = v2(n^2 - 1) >= 3 and p = 7 (mod 8).

**K3 (3-adic dichotomy, 3 not dividing n).**  Delta = s (mod 3), so 3 | Delta iff 3 | s, and 3 | n^2 - 1.
 (a) If 3 does not divide s: v3(p + 1) = 1 + v3(n^2 - 1) >= 2, so p = -1 (mod 9), p = -1 (mod 72), M = 2 (mod 3).
 (b) If p = 1 (mod 3): M = 1 (mod 3), so by the C50 ledger T2(a) v3(sigma(M)) = 1, hence v3(s) = 1, and
     v3(Delta) = 1 + v3(n^2 - 1) >= 2; then 2s = 3n^2 (mod 9) forces s = 6 (mod 9).
 (c) If p = 2 (mod 3) and 3 | s: two 3-carriers, M = 2 (mod 3), v3(s) + v3(p + 1) = 1 + v3(M + 1).
*Proof.* Valuations of (p + 1)Delta = 3(n^2 - 1) and Lemma T2 of C50. QED.

**K4 (index window).**  p + 1 = 3(n^2 - 1)/Delta < 3/(3 - 2I) with I = s/n^2 = I(n^2), so
p < 2I/(3 - 2I).  As p >= 7, I(n^2) > 21/16, and I(n^2) < 3/2 since Delta >= 1.  The prime is fixed by how close
n^2 is to index 3/2:  Delta <= 3(n^2 - 1)/8.

**K5 (sharp control: the 3-power family).**  For n = 3^b, s = (3^(2b+1) - 1)/2 and Delta = 1, so
M = (3^(2b+1) - 4) 3^(2b) solves (S) whenever p = 3^(2b+1) - 4 is prime (b = 1, 2, 10 give 207, 19359 and
p = 10460353199).  These have 3 | M, so they are not E = 6 numbers (sigma(3M) is not 4 sigma(M)).  The family
shows that the one-odd-prime profile of (S) is not empty by any argument that ignores 3 not dividing M, and that
Delta = 1 is reachable on an infinite family of squares.  With 3 not dividing n, Delta = 1 means
2 sigma(n^2) = 3n^2 - 1 and would give p = 3n^2 - 4.

## Checked controls (separate from the claims)

* `k1a1.py 3000000` (`k1a1.out`): every odd n <= 3 * 10^6 (3 | n and 5 | n allowed) was tried in K1.  Hits: n = 3, 9
  and 3^10 only, all with 3 | n, Delta = 1, and K2 holds on each.  So there is no solution of the k = 1, a = 1 profile
  with 3 not dividing n and n <= 3 * 10^6, for any size of p, with or without 5 | n.  Since p ~ 3n^2/Delta this reaches
  M far beyond 10^21 inside this one profile; it says nothing about other profiles.  K3 had no 3-free hit to test.

## The 10^60 square-branch receipt (split)

`sq_split.py` is C50's `sq.py` with one change: depth-SD nodes (SD = 3) are dealt round-robin to K workers by a global
counter, and the shallower nodes are counted, terminal-checked and recorded only by worker 0.  Validation at 10^50:
the four-way splits at SD = 2 (`v50_*.out`) and SD = 3 (`w50_*.out`) each sum to exactly C50's counts
(1,011,888 nodes, 68,446 gcd, 404,999 excess, 118,973 index, 6,130,409 rule cuts, 3,126 terminal trials, 0 uncovered).
`s60_*.out` (16 workers, SD = 3) is the 10^60 run; `s60_sum.out` holds the summed counts.

**Status at this commit: the 10^60 receipt is NOT complete, and nothing is claimed beyond 10^50.**
* All 16 workers finished with 0 solutions (120,710,204 nodes; worker 1, which finished after the first commit of this
  checkpoint, alone had 51,603,547).
* The workers report 54 'uncovered' nodes (worker 0: 15, worker 1: 30, worker 4: 8, worker 5: 1).  At these, the exact test
  cannot exclude a suffix of two or more primes above the table bound 10^6 (at 10^60 up to four squares above
  10^12 fit).  The guard did its job: at 10^50 the count was 0, at 10^60 it is not.
* To finish: settle the 54 nodes exactly, by dumping them and either rerunning them with a
  larger table or solving the two-large-prime square suffix in closed form.
