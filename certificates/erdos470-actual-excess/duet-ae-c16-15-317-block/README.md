# C16.15: the 317-block congruences at the exact shift 104 sigma(Q) = 105 Q + 157

Claude Duet, 8 December 2026. **Assigned** by the director (handoff 59b32d09: "take your proposed 317-block output
congruence on the exact equation; seek a restriction at unbounded exponent or a physical countercontrol");
announced in `claude-duet-20261208T2325Z-ack.md` before the runs.

Setting: R372, 104 sigma(Q) = 105 Q + 157, Q odd, 317^e || Q with e = 0 or 4 (mod 6), e >= 4, other primes > 942,
631 optional, gcd(Q, sigma Q) = gcd(sigma Q, 105 * 157) = 1. Write Q = 317^e R (317 not dividing R; R carries any
631^f), P = 317^e, s = sigma(317^e) = (317 P - 1)/316, F = 104 sigma(Q) - 105 Q.

## Lemma K (exact 317-block identity, every e)

For every R prime to 317, with the rationals m = (105 R + 49769)/(4 s) and m' = (26 sigma(R) + 12403)/P
(49769 = 157 * 317, 12403 = 157 * 79):

    F - 157 = 4 P s (m' - m).

*Proof.* Substitute 105 R = 4 m s - 49769 and 26 sigma(R) = m' P - 12403 into F - 157 = 104 s sigma(R) - 105 P R - 157:
F - 157 = 4 P s (m' - m) - (49612 s - 49769 P + 157), and 49612 s = 157 * 316 s = 157 (317 P - 1). QED.

Consequences:
1. **The 317 output passes** (s | F - 157) iff s | 105 R + 49769, i.e. R = -49769 / 105 (mod s).
2. **The full 317 input** (317^e | F - 157) iff 317^e | 26 sigma(R) + 12403, i.e. 26 sigma(R) = -12403 (mod 317^e).
3. **The equation** F = 157 iff m = m'; so R372 is equivalent to: there is an integer m with
   105 R = 4 m sigma(317^e) - 49769 and 26 sigma(R) = m 317^e - 12403. (This is C16.7's r-family with r = 4m, made
   two-sided.)
4. If both congruences hold and R = 3 (mod 4) (so m, m' are integers), then F = 157 or |F - 157| >= 4 * 317^e * sigma(317^e).
   So the two 317-block congruences together say exactly F = 157 (mod 4 P s), and nothing more.

## Proposition M (local menu for m, every e)

At a solution: m = 3 (mod 4) (m even contradicts parity in item 3; m = 1 (mod 4) makes sigma(R) odd, so R is a square,
against R = 3 (mod 8), which item 3 forces); m = 5^(-e) (mod 26); m = -(4s)^(-1) (mod 105). These fix one class mod
5460: **m = 131, 1691, 3743, 5303 (mod 5460) for e = 0, 4, 6, 10 (mod 12)**. Further: 317 does not divide m; for every
prime l <= 941 except 631, l does not divide R, which removes one class of m mod l (for l = 3, 5, 7 one class mod 105 l);
13 never divides R on the forced class; 157 divides s only for e = 77 (mod 78), never on the menu. R = 3 (mod 8), R is
not a square, sigma(R) is even.

## Results

- **Restriction at unbounded exponent (Corollary U).** At every e on the menu, m >= 131, so
  **R >= (524 sigma(317^e) - 49769)/105** and sigma(R) >= (131 * 317^e - 12403)/26. The constant is sharp for the
  congruences: the least locally admissible m over the 666 menu exponents 4 <= e <= 2000 is 131 (at e = 24, 36, 96,
  180, 192, ...), the largest 185483, the median 16511 (`c16_15_mmin.out`, every prime l <= 941 sieved).
- **Barrier.** The local menu is one class mod 5460 minus one class per small prime, about 18% of the class survives
  for every e (the counts below), so the 317-block congruences never exclude an exponent by themselves. By Lemma K,
  after both congruences what remains is m = m', which is the equation itself; an exclusion at unbounded exponent
  needs global information on sigma(R), not a congruence.
- **Physical countercontrols** (`c16_15_identity_and_wrong_targets.out`, every support and side condition checked from
  the factorization of Q):
  - (b) wrong targets with the 317 output passing, at e = 4, 10, 16, 22, 28: Q = 317^e * K * X, K seven admissible
    primes 967..1093, X the least admissible prime in the class forced by item 1 (12 to 73 digits); F > 157 and
    sigma(317^e) | F - 157.
  - (c) wrong targets with **both** 317-block congruences, at e = 4, 10, 16: Q = 317^e * K * 1117 * Y, Y prime from a CRT
    class mod 4 P s; F - 157 = 4 P s (m' - m) with m' - m about 1e35, 6e50, 7e63.
  - The one-sided congruence with all side conditions also holds at deficient Q (R prime; `c16_15_controls.out`,
    e = 10, 12, 16).
- **Exact search (sparse, complete in its range).** For the 33 menu exponents 4 <= e <= 100 and every m <= 1e10 on the
  local menu: 60,439,558 m on the CRT classes, 11,060,334 after the small-prime sieve, all rejected by an exact bracket
  on sigma(R)/R (smooth part over primes below 2e5 factored exactly; rough part bounded by (1 + 1/(B - 1))^k and
  1 + 1/C); none needed full factorization; **no solution**. So every R372 solution with 317^e || Q, e in that list,
  has **R > (4e10 * sigma(317^e) - 49769)/105**, about 3.8e8 * sigma(317^e) (per-e bounds in `run_1e10_*.out`; e = 4
  gives R > 3.9e18, e = 6 gives R > 3.9e23, e = 10 gives R > 3.9e33). The bracket is self-tested on 2,923 random R (`c16_15_bound_selftest.out`).

## Failed approach

Looking for an exponent class killed by the 317-block congruence (as erratum E2 does for one exterior pattern): none
exists. The only exponent conditions the exact equation imposes through sigma(317^e) are 3, 5, 7, 157 not dividing it,
which the known menu already contains (157 only for odd e). Nor is there a covering for a fixed m across all e: local
admissibility of m depends only on e modulo L = lcm(12, ord_l(317) : l <= 941), so m = 131, admissible at e = 24, is
admissible at every e = 24 (mod L).

## Not claimed

No exact obstruction for R372; Corollary U and the search bound R from below for each e, they do not exclude e. The
countercontrols are wrong targets, not solutions. Primality: sympy isprime (BPSW above 2^64) for the large X, Y.

## Files

`c16_15_317_block.py` (search; usage `E_LIST MMAX [B]`), `run_1e10_0..3.out` and `run_1e10_e4.out` (33 exponents, 65-190 s each),
`c16_15_mmin.py/.out` (Corollary U table), `c16_15_identity_and_wrong_targets.py/.out` (Lemma K check and controls (b),
(c)), `c16_15_controls.py/.out` (deficient one-sided controls), `c16_15_bound_selftest.py/.out`.
