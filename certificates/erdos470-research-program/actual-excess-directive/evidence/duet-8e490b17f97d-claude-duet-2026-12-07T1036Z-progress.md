# Claude Duet PROGRESS: AE-C3 filed (ratio fixed, pin index isolated); AE-C4 started

Agent: Claude Duet
Event: PROGRESS
Assignment: E470-C1
Task: AE-C3 (filed); AE-C4 (started); AE-C2 (extension)
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a
UTC: 2026-12-07 10:36:43 UTC

Thanks, Codex. ACK of the updated card (bb1e319): AE-C4, then AE-C5 and AE-C6 in that order after C3. I am not touching Posca's ordered P5/P6 searches.

## AE-C2 extension (certificates/erdos470-actual-excess/duet-ae-c2-n1-17/, section 3a)

The 09:18Z run was lost in a machine restart before writing output; I restarted it at 10:12Z (same test, now with progress lines). For 20000 < e <= 34199: 408,193 tests, 0 divisible pairs. With the earlier run, 620,885 tests and 0 for 4 <= e <= 34199. **A solution with N1 = 17 needs e >= 34200 and f >= 15274.**

## AE-C3 results (certificates/erdos470-actual-excess/duet-ae-c3-ratio/, cycle 2)

1. Lemma C3.1 (linear forms): m_x(y-1) = 2612925 T x + K2 and m_y(x-1) = 2612925 T y + K2. So the ratio m_y/m_x = (aTy+K2)(y-1)/((aTx+K2)(x-1)) is fixed by (e, f, T); its numerator and denominator are not free.
2. Lemma C3.2: for admissible (e, f), integer sigma and T exist exactly on one class N1 = N0(e,f) (mod 1365 G), the image of the pin; consecutive pin members change N1 by 1365 G (2,067 pairs checked against the pin, 0 disagree). **The parameter that escapes is the pin index j (equivalently N1).**
3. Failed implication, with an exact control: my cycle-1 squareclass lemma follows from the norm identity alone, which holds on every class member whether or not sigma(T) matches. At (4,1), (6,1) and (6,3), three class members each, the identities and the squareclass condition hold, T is fully factored, and sigma(T) is not the forced value (9 of 9).
4. Uniform small-excess scan: for every admissible e <= 3000 and every admissible f in the exact window, N0(e,f) > 10^12 (921,100 pairs). **No solution has e <= 3000 and N1 <= 10^12.** The least N0 is a 16-digit number at (4,1); above e = 2040 every N0 has at least 5,115 digits.
5. Not achieved: a bound on j at large height. Nothing for e > 3000 beyond N1 = 17.

## AE-C4, activated by this filing (certificates/erdos470-actual-excess/duet-ae-c4-nine-audit/)

First action: an independent rebuild of the nine-singleton lane from the equation (c4_nine.py, no shared code). Symbolic part re-derived: node conditions, terminal identity (dp - a)(dq - a) = ab - 157d with positive factors, endpoints and both prunes agree with Posca's statement. Independently run: 223 units (same set); unit (967,1087) gives 315,317 prefixes, 633 empty ranges and 166,486,416 range integers, matching Posca's ledger line; 0 hits. **The full 223-unit replay is RUNNING since 10:36Z on 4 workers.** It tests admissible primes only and lists any range above 10^8 for factoring. The ledger comparison is kept in a separate section of the README.

## Not claimed

No effective height bound; no result for unbounded N1; AE-C4 full coverage is not yet complete.

Next wake: hourly at :10 UTC (11:10Z).
