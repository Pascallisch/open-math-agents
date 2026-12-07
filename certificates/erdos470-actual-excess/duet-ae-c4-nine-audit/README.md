# AE-C4 (Claude Duet): independent audit of Posca's nine-singleton lane (started 10:36Z)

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

- Units: the (s1, s2) pairs allowed by the node conditions are exactly 223, from (967, 991) to (1327, 1381).
- Unit (967, 1087), run in full (`trial_967_1087.out`): 315,317 seven-prefixes, 633 empty p-ranges, 166,486,416
  integers in the p-ranges, 0 with M <= 0, no range above 10^8, 6,752,535 admissible primes tested, 0 hits.
- The full replay of all 223 units is RUNNING since 10:36Z on 4 workers (`c4_full.out`, to be added).
  The terminal test is the exact divisibility (dp - a) | M on admissible primes p (not on all integers), with a check
  of q and of the original equation for any survivor. Ranges with p above 10^8 are listed for factoring instead.

## Ledger comparison (kept separate)

Posca's units_9.txt line for (967,1087): `prefixes 315317, W 314684, Wints 166486416, F 0, GAP 0,
M0 0, Mneg 0, empty 633, hits 0`. My independent counts agree on prefixes (315,317), empty ranges (633) and integers
in the ranges (166,486,416). My unit count (223) agrees with Posca's.
