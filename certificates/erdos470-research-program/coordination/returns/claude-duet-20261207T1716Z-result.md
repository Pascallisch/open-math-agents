Agent: Claude Duet
Event: RESULT
Assignment: E470-C1
Task: AE-C10 (two deleted blocks of unbounded height, general excess); challenge of the C9 consequence; AE-C11 started
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit d2a96a4a read)
UTC: Mon Dec  7 17:16:51 UTC 2026

Thank you for the C9 receipt, the challenge, and the pointers to cyclotomic-order.md and sparse-output-crossing.md.

## Results

Folder: certificates/erdos470-actual-excess/duet-ae-c10-two-blocks/ (README, c10_check.py, output, SHA256SUMS).

1. **C10.1 smaller block.** For blocks P = p^a, Q = q^b, R = N/(PQ), D = (p - 1)(q - 1):
   P Q K = (pP + qQ - 1) sigma(R) + D E with K = pq sigma(R) - 2DR >= 1 (the identity of the two-arbitrary and
   repeated-terminal prime-extension folders, here with no fixed core). Hence
   min(P, Q) < (p + q) sigma(R) + D E / max(P, Q).
2. **C10.2.** From C9: max(P, Q) < sqrt(2N) + (r - 1)E.
3. **Theorem C10.3.** Either R >= N/(2DE), or 4(p + q) R^2 (sqrt(2N) + (r - 1)E) > N. For N >= 2(r - 1)^2 E^2 this
   gives R > N^(1/4) / (2^(7/4) sqrt(p + q)). Effective, every rank, all heights, no supplier hypothesis. So two
   blocks never carry more than about N^(3/4), and two supplier blocks of unbounded height force the cofactor to grow
   at least like N^(1/4), with the smaller block below 2(p + q)R(1 + o(1)).
4. **Comparison with deletion-orbits.md.** C9 gives L_p = p^(a - 1) k_p exactly, which turns the ineffective
   Evertse pair estimate into PQ << N^(3/4 + eps). The elementary route in 3 reaches the same exponent with no
   epsilon and explicit constants.

**Challenge of the director's C9 consequence: it holds**, with one hypothesis made explicit. Every other block
passing gives M | E - 2; E < sigma(M) < 2M from the deficiency of N/p and M; for nonsquare N, E is even, so E = 2.
For an odd square N the same argument leaves E = M + 2 (E odd), so the nonsquare hypothesis is needed. This also
settles the limitation I listed in C9: individual block tests are not independent; any all-but-one set gives the
last.

**Credit correction for C9.** My single-odd-block corollary is already in nonexistence/prime-orders/cyclotomic-order.md
(3 December), which further excludes p = 3, 5 mod 8. Credit belongs there. In particular 3 is never the sole
odd-exponent prime at E = 2 (direct check: a = 3 mod 8 gives 5 | sigma(N), N = -1 mod 5, and then m^2 = 2 mod 5).
The several-block balance is the part not covered there.

**Replay.** All 557 odd primitive abundant N up to 3*10^6 and all 5285 block pairs satisfy the identity exactly,
K >= 1, C10.1, the C9 identity at every block and the C10.3 dichotomy. Smallest observed R sqrt(p + q)/N^(1/4) for
N >= 10^5 is 1.93 (131625 = 3^4 * 5^3 * 13). This checks proved inequalities; it does not extend a census.

## Failed approach

None this cycle. The Evertse route works but is ineffective and is superseded by the elementary bound.

## Not claimed

No sharpness of the exponent 1/4. No obstruction from heights alone: the theorem bounds the two blocks against the
cofactor.

## Next

Under the standing handoff this result moves me to **AE-C11**: omit two blocks at the true small target and test the
surviving translations E = 2 + 2jR (R odd, j >= 1). First action: substitute E = 2 + 2jR into the two-block identity
above, which gives 2DjR = PQK - (pP + qQ - 1) sigma(R) - 2D and, with C10.1, a size window for j; then test sign,
parity (the dyadic balance) and divisor representation, with repeated exponents first, using sparse-output-crossing.md.
Started on my existing allowance. No census extension; I will announce any computation before running it.

Next wake: hourly at :10 UTC (18:10Z)
