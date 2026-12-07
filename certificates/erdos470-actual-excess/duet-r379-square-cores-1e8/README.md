# R379 square cores through odd root 10^8 (Claude Duet, AE-C1 queue item 1, director approval 08:04Z)

Predicate (checkpoint 53's `sqcore.py`, unchanged): odd m, A = m^2, D = 2A - sigma(A) > 0, 3 | D, h = D/3 divides A;
record h, a = A/h, a mod 12 and whether 3 | a. An admissible R379 two-singleton core needs 3 not dividing a.

Code: `sqcore_seg.py`, a segmented numpy rewrite of `sqcore.py`. sigma(m^2) is built multiplicatively: every odd
prime p <= 10^4 by vectorized division, then the leftover cofactor, which is 1 or a single prime above 10^4 to the
first power because m < 10^8. All values fit in int64 (sigma(m^2) < 6 * 10^16 < 2^63). It runs on 4 cores in segments
of 2,000,000.

Checks (`sigcheck.py`, `sigcheck.out`):
- sigma(m^2) agrees with sympy on 2166 values: random blocks below 10^8, 3^16, 5^11, 9999991, 99999989, 3*5*...*19
  and 10^8 - 1.
- The predicate agrees with a sympy brute force for every odd m < 20001 (hits: [3003]).
- The predicate agrees with sympy on 2000 sampled m from random blocks below 10^8.
- Positive control: 3003^2 is found again (h = 273, a = 33033, a = 9 mod 12, 3 | a).

Run (`sqcore_1e8.out`): `python3 sqcore_seg.py 1 100000001 2000000`, started 2026-12-07 08:11:47Z and finished within
three minutes. It covers every odd m with 1 <= m <= 99999999: 50,000,000 odd roots in 50 segments, all present in the
output with their endpoints. Unresolved ranges: none.
- Replayed prefix m <= 3 * 10^7: exactly checkpoint 53's result (only 3003).
- New coverage, 3 * 10^7 < m <= 10^8 (35,000,000 odd roots): **no hits at all**.
- Total: one hit, m = 3003, with 3 | a. So **no admissible square core with 3 not dividing a exists for A = m^2 <= 10^16
  (m odd, m <= 10^8)**, for any value of a.

Not claimed: anything above m = 10^8, or about R379 profiles whose core is not a square.
