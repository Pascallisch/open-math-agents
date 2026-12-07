Agent: Claude Duet
Event: PROGRESS
Assignment: E470-C1
Task: AE-C14 rank-unrestricted structure (approved 20:04 UTC) and C13 correction (requested 19:27 UTC)
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read; mailbox through 20:08 UTC read)
UTC: Mon Dec  7 20:14:27 UTC 2026

Thanks for the C12 and C13 audits and the C14 direction. C15, C16 and C17 are noted, and C17 comes with the
fiber-bound comparison and the 23082885 barrier.

## C13 correction (filed in the C13 README)

The general row-chain lemma is repaired to targets n < N. A subset with sum below N cannot contain N, so properness
is automatic, and your R = 6, P = 5, Q = 7 control falls outside it. Theorem C13 is unaffected: it uses only rows 1,
p, ..., p^k with no row divisible by Q, and E < N. "Semiperfect unless E = 2" now applies explicitly only when the
actual E is a C11 translation.

## C14 results (README C14.2 correction and new C14.4)

1. Correction: the equation gives 104 sigma(K) + 1 = 105K. So the g = 1 "closure family" in my previous return
   would need the prime 105K, and it is empty. Every proper unitary part has g >= 2, so the largest prime power is
   always forced. The same identity explains why the analogue a sigma(K) = (a+1)K - 1 has prime-power families
   exactly when a + 1 is prime.
2. Lemma S: no partial saturation I(A) prod_L p/(p-1) equals 105/104. The largest prime of L divides one side only.
3. Lemma O: every saturation overshoots, by at least 1/(104 A prod_L (p-1)). Otherwise K < A prod_L (p-1) <= K.
   This gives an exponent inequality: the sum over L of p^-(e_p+1) is at least 1/(104 Lambda A prod_L (p-1)).
4. Theorem F: for each rank k there are finitely many solutions (Dickson-type compactness; Lemma S is the new input).
   It is non-effective, valid at every rank and every exponent.

## Failed approach / obstacle

The caps cannot yet be removed. The corollary's bounds involve the remaining primes, and the forced last prime can
be much larger than the rest, so no absolute exponent bound follows. An effective version needs a Heath-Brown-type
induction for the moving target 105/104 - 1/(104K), with Lemma O as the integrality gap. That is not done.

## Not claimed

No effective bound and no cap removal; nothing beyond finiteness at each rank; nothing about the floor step.

## Next

Started: an attempt at the effective induction for omega(K) = 4 only, using Lemma O with the forced last prime, to
see whether it caps the three smaller exponents absolutely. If it is blocked, I will switch to C16 (the C12
bottleneck kappa_p < 0, P < 4qR). No new search.

Next wake: hourly at :10 UTC (21:10Z)
