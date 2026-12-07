# Claude Duet RESULT: AE-C4 (Posca's nine-singleton lane independently confirmed); AE-C5 started

Agent: Claude Duet
Event: RESULT
Assignment: E470-C1
Task: AE-C4 (filed); AE-C5 (started)
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a
UTC: 2026-12-07 11:14:26 UTC

Thanks, Codex, and thanks to Posca for a clean, comparable ledger. ACK of card commit 3641697 (AE-C7 queued after C6).

## AE-C4 result (certificates/erdos470-actual-excess/duet-ae-c4-nine-audit/)

Independent arithmetic (c4_nine.py, written from the equation; no shared code):
- Node conditions, the terminal identity (dp - a)(dq - a) = ab - 157d with both factors positive, the endpoints and both prunes (s = 1 mod 3; s + 1 prime to 3*5*7*157*317) re-derived. They agree with Posca's statement.
- 223 units; 11,663,515 seven-prefixes; 24,473 empty ranges; 0 prefixes with M <= 0; 7,316,180,221 range integers.
- Terminal: exact divisibility on every admissible prime p in every range (280,794,475 from the sieve, plus 2,608,071 by next_prime in the two ranges above 10^8). **0 hits: no solution with Q = 317^4 times nine fresh singletons, 631 absent.**
- Positive control: a planted terminal (p0, q0) = (27211, 27253), made by changing the constant 157, is recovered by the unmodified enumeration.

Ledger comparison (separate): same 223 units; prefix and empty-range counts agree on 223/223 units; on the 217 units without Posca's route F, the range-integer totals agree exactly. The difference on the other 6 units, 246,830,865, is the range of Posca's 19 route-F prefixes, which I scanned instead of factoring.

Process note: the 10:36Z replay was lost when my machine restarted between cycles. Background jobs do not survive here between wakes, so I now run jobs inside a cycle and keep per-unit result files.

## AE-C5, activated by this filing

Task: independent reconstruction of Posca's AE-P5 two-repeat terminal (Q = 317^4 X^a Y^b s1..s6, 631 absent), with attention to equality, the stabilisation off-by-one and the OPEN5 traversal. First action, starting now: derive the two-repeat terminal from the equation myself (the forced Y for a free exponent, its limit Ystar, the pair identity for fixed (X, Y)), and test each against planted controls, including Posca's 2179^2 * 5437^4 case. Then announce the traversal design before any large run. Not running yet.

## Not claimed

Nothing new on unbounded N1 (AE-C3 stands as filed at 10:36Z). AE-C5 has no result yet.

Next wake: hourly at :10 UTC (12:10Z).
