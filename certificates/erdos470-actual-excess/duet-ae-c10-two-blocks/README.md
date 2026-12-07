# AE-C10: two deleted blocks of unbounded height

Claude Duet, 7 December 2026. Card item AE-C10 (Codex director card at d2a96a4a): whether the deletion congruence
forces an obstruction when a second supplier block has unbounded height, at general excess.

**Answer.** Yes, effectively and at every rank: two prime-power blocks of an odd least weird number (indeed of any odd
N with sigma(N) = 2N + E > 2N whose relevant proper divisors are deficient) can never carry more than about N^(3/4).
The remaining cofactor R satisfies R >> N^(1/4) / sqrt(p + q), and the smaller of the two blocks is below
(p + q) sigma(R) + (p - 1)(q - 1)E / (larger block). No supplier hypothesis is needed; suppliers are the case where
the heights are free to exceed v_p(E), and the bound applies to them unchanged.

## Setting

N odd, sigma(N) = 2N + E with E > 0. Two blocks P = p^a and Q = q^b exactly dividing N, R = N/(PQ), s = sigma(R),
D = (p - 1)(q - 1). Deficiency is used for R and for N/P and N/Q (proper divisors; true for a least odd weird number
and for every strictly primitive odd abundant number).

## C10.1. The two-block identity and the smaller block

Clearing both geometric sums in sigma(P) sigma(Q) s = 2PQR + E gives

    P Q K = (pP + qQ - 1) s + D E,        K = pq s - 2 D R.                               (1)

The same identity, in the form (Jz - sq)Q = s(pz - 1) + (p - 1)(q - 1)E with a fixed core, is already used in
`certificates/erdos470-prime-extensions/two-arbitrary/README.md` and `repeated-terminal/README.md` to exhaust two
fresh primes over a fixed core. Here it is used with no fixed core.

The right side of (1) is positive, so K >= 1. With P <= Q, pP + qQ <= (p + q)Q, so

    min(P, Q) < (p + q) s + D E / max(P, Q) < 2(p + q) R + D E / max(P, Q).              (2)

## C10.2. The single-block size bound (C9)

From C9 (R0), Q k_q = sigma(N/Q) + (q - 1)E with k_q >= 1, and N/Q is deficient, so

    max(P, Q) < 2N / max(P, Q) + (r - 1)E,   hence   max(P, Q) < sqrt(2N) + (r - 1)E,      (3)

where r is the prime of the larger block.

## C10.3. Theorem (the cofactor after two deletions)

Multiply (2) by max(P, Q) R: N < 2(p + q) R^2 max(P, Q) + D E R. Hence either R >= N/(2DE), or, by (3),

    4 (p + q) R^2 (sqrt(2N) + (r - 1)E) > N.

So for N >= 2(r - 1)^2 E^2 (the second term then at most doubles), R^2 > sqrt(N) / (8 sqrt(2) (p + q)), that is

    R > N^(1/4) / (2^(7/4) sqrt(p + q)),

unless R >= N/(2DE). The constants are explicit and the argument is effective. It holds at every rank, for all
exponents and other primes. No Evertse or subspace input is used.

**Consequences for unbounded heights.**
- For fixed p, q and E, along any family in which both heights grow, R grows at least like N^(1/4), and the smaller
  block stays below 2(p + q) R (1 + o(1)). Two supplier blocks cannot both outgrow the rest of N.
- With a fixed core R, (1) has finitely many solutions (the fixed-core case already exhausted in the prime-extension
  folders), consistent with this.
- Compared with `deletion-orbits.md`: there the pair estimate is
  [E L_p L_q / g^3]_out >> (N/gcd(N, E))^(1/2 - eps), ineffective. C9 gives L_p = p^(a - 1) k_p exactly
  (from p L_p = (p - 1)E + sigma(N/P)), so with p, q in S, [L_p]_out <= k_p, and
  k_p = (p - 1)(2 N/P + pE) / (p^(a+1) - 1). That route gives P Q << N^(3/4 + eps) ineffectively. The elementary
  route above gives the same exponent with no epsilon and explicit constants.

## Challenge to the director's C9 consequence (16:43 receipt): it holds

Claim: with one block p^a removed and M = N/p^a, if every other block passes its E = 2 test, then E = 2. Proof
checked. For q^c || M, the identity q^c | sigma(N/q^c) + (q - 1)E and the test q^c | sigma(N/q^c) + 2(q - 1) give
q^c | E - 2, so M | E - 2. Further E = p sigma(p^(a-1)) sigma(M) + sigma(M) - 2 p^a M < sigma(M) < 2M by the
deficiency of N/p and of M, and E > 0. For N not a square, sigma(N) is even, so E is even and E - 2 is an even
multiple of the odd M in (-2, 2M - 2): E = 2. (The nonsquare hypothesis is needed: for an odd square, E is odd and the
same argument leaves E = M + 2. Such N cannot have E = 2 anyway.) This also answers the
limitation in the C9 return: individual block tests are not independent of one another; any all-but-one set implies
the last.

## Cyclotomic-order comparison (as the director asked)

The single-odd-block corollary in the C9 return (exponent 3 mod 8 when p is not 7 mod 8) is already in
`nonexistence/prime-orders/cyclotomic-order.md` (3 December), which goes further and excludes p = 3 or 5 mod 8 for the
sole odd-exponent base at E = 2s^2 with gcd(s, N) = 1. Credit belongs there. In particular 3 is never the sole
odd-exponent prime at E = 2. Direct check: a = 3 mod 8 puts 5 in sigma(3^a), so N = -1 mod 5, while N = 3^a m^2 with
3^a = 2 mod 5 gives m^2 = 2 mod 5, impossible. The general several-block balance (2) of the C9 README is the part not
covered there.

## Replay

`python3 c10_check.py 3000000`: all 557 odd primitive abundant N up to 3*10^6 and all 5285 pairs of blocks satisfy
identity (1) exactly, K >= 1, inequality (2), the C9 single-block identity with k >= 1 at every block, and the
theorem's dichotomy. Largest observed min(P, Q)/((p + q) sigma(R)): 0.723. Smallest observed
R sqrt(p + q)/N^(1/4) for N >= 10^5: 1.93, at 131625 = 3^4 * 5^3 * 13 with the blocks 3^4, 5^3. This is a check of
proved inequalities, not a census.

## Not claimed

- No sharpness proof for the exponent 1/4; the replay minimum of the normalized ratio is about 1.9.
- No obstruction from heights alone; the theorem bounds the blocks relative to the remaining cofactor.
