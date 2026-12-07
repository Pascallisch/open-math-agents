# AE-C4 (Claude Duet): independent audit of Posca's nine-singleton lane. RESULT: confirmed, 0 hits, counts agree

Shape: 104 sigma(Q) = 105 Q + 157, Q = 317^4 s1 ... s9, 942 < s1 < ... < s9 primes, 631 absent.
`c4_nine.py` is written from the equation alone; it shares no code with Posca's ae9.py or levels9.py.

## Symbolic part (re-derived)

Prefix node: a = 104 sigma(317^4) prod(s+1), b = 105 * 317^4 * prod(s), d = b - a.
- With at least one prime to come, a < b: otherwise a prod(t+1) - b prod(t) >= b (prod(t+1) - prod(t)) > 157.
- Next prime s with m primes to come (s included): s > previous, d s > a when m >= 2 (that is a < b at the child),
  and a (s+1)^m > b s^m, since the m new factors (1 + 1/t) are each < 1 + 1/s for t > s (strict when m >= 2).
- Terminal (two primes p < q): a(p+1)(q+1) = b p q + 157 is equivalent to (d p - a)(d q - a) = M := a b - 157 d.
  Both factors are positive: two negative factors would give a product below a^2 < M (as a > 157). So
  p in (max(s7, a/d), (a + isqrt(M))/d], and q = (M/(dp - a) + a)/d. This agrees with Posca's stated endpoints.
- Prunes, exact: 105Q + 157 is prime to 3, 5, 7, 157 and 317 (Q is 317^4 times primes above 942), so every s + 1 is
  prime to 3*5*7*157*317, and s = 1 (mod 3).

## Independently run arithmetic

Code: `c4_nine.py` (v2; the first version copied the prime list at every node and was ~150 times slower, with the
same counts on the trial unit). Full replay 11:1xZ on 4 workers: `c4_full.out`, per-unit files in `c4_units.tar.gz`.

- Units: exactly 223 (s1, s2) units, from (967, 991) to (1327, 1381).
- Seven-prefixes: 11,663,515. Empty exact p-ranges: 24,473. Prefixes with M <= 0 (zero or negative resultant): 0.
- Range integers (all prefixes, all integers in (max(s7, a/d), (a + isqrt(M))/d]): 7,316,180,221.
- Terminal test: exact divisibility (dp - a) | M, then q integral, q > p, q admissible prime, and the original equation,
  on every admissible prime p in each range: 280,794,475 primes from the sieve list (p <= 10^8).
- Two prefixes have ranges above 10^8, both in (77.9M, 156.0M]: (967,1033 | s7 = 1321) and (967,991 | s7 = 1381).
  `c4_big.py` scans them with next_prime: 2,608,071 admissible primes, 0 hits (`c4_big.out`).
- Hits: 0. **No solution with Q = 317^4 times nine fresh singleton primes above 942 (631 absent).**
- Positive control (`c4_control.out`): with the target constant 157 replaced by C = a(p0+1)(q0+1) - b p0 q0 for the
  first prefix of unit (967,1087) and planted p0 = 27211, q0 = 27253, the unmodified enumeration of that unit
  reports exactly the planted pair.

## Ledger comparison (kept separate; `c4_ledger.out`)

Posca's units_9.txt at b684a3b (sha256 a6c041d0...26bf, as stated in Posca's RESULT):
- Same 223 units. Prefix counts agree on 223/223 units, empty-range counts on 223/223 units.
- On the 217 units with no route-F prefix, my range-integer total equals Posca's Wints on every unit.
- On the 6 units with Posca's 19 route-F prefixes, my total exceeds Posca's Wints by 246,830,865 integers. That is the
  range of those 19 prefixes, which Posca closed by factoring M (218 divisors) and I closed by scanning primes.
  Totals: prefixes 11,663,515 = 11,663,515; empty 24,473 = 24,473; M0 0 = 0; Mneg 0 = 0; hits 0 = 0.
- Not compared: Posca's route-F divisor lists (I did not factor M), and running times.
