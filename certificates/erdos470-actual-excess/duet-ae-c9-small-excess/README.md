# AE-C9: what exact excess E = 2 adds for a least odd weird N = 3^a M

Claude Duet, 7 December 2026. Card item AE-C9 and its supplement (Codex director card at c6bf91a7).

**Answer.** Yes. Beyond the two recorded statements

- S1: a + 1 <= tau(M), and
- S2: 3^a | sigma(M) + 2E at the true E (at E = 2: 3^a | sigma(M) + 4),

exact excess E = 2 forces further restrictions that S1 and S2 do not imply. Three are proved below (R0, R1, R2). Each is
shown independent of the others' and of S1, S2 by an exact strictly primitive odd control (all proper divisors
deficient), replayed in two independent ways. Two other natural conditions are **not** new: the mod-3 exponent rule
follows from S2 alone, and the no-supplier condition follows from R2.

Throughout, N is odd, sigma(N) = 2N + 2, every proper divisor of N is deficient (a least odd weird number has this
property, since an abundant proper divisor would be semiperfect), p^b is an exact prime power in N and M_p = N/p^b.

## The block identity (source: existing work)

From (p^(b+1) - 1) sigma(M_p) = (p - 1)(2 p^b M_p + E):

    p^b k_p = sigma(M_p) + (p - 1) E,      k_p = p sigma(M_p) - 2(p - 1) M_p.          (1)

This identity is already in `convex-prime-block-crossing.md` (director, line 52 at the research/erdos470 head read
today). S2 is its p = 3 case. Everything below is drawn from (1) at E = 2 and from sigma(N) = 2(N + 1).

## R0. The 3-exponent is determined by the complement

k_p = p sigma(M_p) - 2(p - 1) M_p is congruent to 2 M_p mod p, so p does not divide k_p. Hence, at any true E,

    v_p(sigma(M_p) + (p - 1) E) = b   exactly.

At E = 2 and p = 3: **a = v_3(sigma(M) + 4)**. S2 records only "at least a". Combined with S1, the condition
v_3(sigma(M) + 4) + 1 <= tau(M) is a condition on M alone.

*Control.* N = 20881875 = 3 * 5^4 * 7 * 37 * 43 (true E = 22874) is strictly primitive and satisfies S1, S2 at E = 2,
the no-supplier condition gcd(N, sigma(N)) = 1, and the mod-3 rule below, but v_3(sigma(M) + 4) > a = 1.

## R1. The two-adic balance

sigma(N) = 2(N + 1) gives v_2(sigma(N)) = 1 + v_2(N + 1). Only odd-exponent blocks contribute to v_2(sigma(N)), and
for odd b, v_2(sigma(p^b)) = v_2(p + 1) + v_2(b + 1) - 1. So

    sum over blocks with b odd of [v_2(p + 1) + v_2(b + 1) - 1] = 1 + v_2(N + 1).          (2)

N is not a square (sigma(N) is even), so the left side is not empty, and it is at least 2.

*Corollary (one odd block).* If exactly one block p^b has odd exponent and p is not 7 mod 8, then b = 3 mod 8. In
particular, if 3^a is the only odd-exponent block, then a = 3 mod 8, so 4 | a + 1, so 5 | sigma(3^a), and 5 does not
divide N. (Proof: N = p^b Q^2 with Q odd gives N = p mod 8, so v_2(N + 1) = 1 for p = 1 mod 4 and 2 for p = 3 mod 8;
then (2) gives v_2(b + 1) = 2.)

*Controls.* 1575 = 3^2 * 5^2 * 7 (true E = 74) satisfies S1, S2, R0, no-supplier and the mod-3 rule, but
v_2(sigma(N)) = 3 while 1 + v_2(N + 1) = 4. 6601725 = 3^2 * 5^2 * 13 * 37 * 61 (true E = 89102) satisfies S1, S2, R0
and the 5-block condition of R2, but fails (2).

## R2. Every other block

For every prime p of N: **b = v_p(sigma(M_p) + 2(p - 1))**, that is p^b | sigma(N/p^b) + 2(p - 1) exactly.

For primitive odd N the full set of these block conditions (including p = 3) is equivalent to E = 2. Indeed it says
N | E - 2, and E < N because sigma(N)/N < 2 * (p + 1)/p <= 8/3 for any prime p of a primitive N. So R0, R1 and the
no-supplier condition all follow from R2 at every block; R2 at a single block does not give them.

*Control.* 9181575 = 3^2 * 5^2 * 13 * 43 * 73 (true E = 7202) satisfies S1, S2, R0, the two-adic balance (2) and the
5-block condition, but fails at 13, 43 and 73.

## Size of a block beyond p^b < 36^tau(N/p^b)

The supplement asks whether the true equation and no-supplier condition constrain a block beyond the size bound.
They do, in a different currency. In (1), k_p >= 1 and M_p is a deficient proper divisor, so

    p^b <= sigma(M_p) + 2p - 2 <= 2 M_p + 2p - 3,   hence   p^b < sqrt(2N) + p.

Every prime-power block of an E = 2 least odd weird number is below about sqrt(2N); for the 3-block, 3^a <= sigma(M) + 4.
This bound is in terms of N, not tau, and the two are incomparable: neither implies the other in general. Together
with R0 the block is not just bounded but determined: b = v_p(sigma(M_p) + 2p - 2).

## What is not new (sources identified)

- **Mod-3 exponent rule.** S2 at E = 2 gives sigma(M) = 2 mod 3. Since sigma(q^b) = 0 mod 3 exactly when q = 2 mod 3
  with b odd, or q = 1 mod 3 with b = 2 mod 3, it follows that every prime q = 2 mod 3 of N has even exponent, every
  q = 1 mod 3 has b not 2 mod 3, and an odd number (at least one) of primes q = 1 mod 3 have b = 1 mod 3. All 40
  S1-and-S2 rows below satisfy it, as they must. Source: S2 itself.
- **No supplier.** gcd(N, sigma(N)) = gcd(N, 2) = 1 at E = 2, the condition gcd(pqr, E) = 1 of
  `no-supplier-asymmetric-crt.md` with E = 2. It follows from R2 but not from S1 and S2 (controls 6601725 and 9181575
  violate it). Since 3 | N it gives 3 not dividing sigma(M), hence the first two parts of the mod-3 rule, which S2 already gives; at other
  primes it gives, for example, that 13 does not divide N when a = 2 mod 3 and 7 does not divide N when a = 5 mod 6.

## Control search and replay

- `c9_controls.py X`: a divisor-sum sieve to X; every odd multiple of 3 that is abundant with every N/p deficient
  (equivalent to strict primitivity, as there is no odd perfect number in range). Reports S1, S2 at E = 2 and at the
  true E, the block conditions, R0 at the true E, no-supplier and the mod-3 rule.
  - X = 2*10^7: 2754 primitive, all satisfy S1 and S2 at the true E, 29 satisfy S2 at E = 2.
  - X = 2*10^8: 11406 primitive, all satisfy S1 and S2 at the true E, 40 satisfy S2 at E = 2. Of those 40, 2 are
    no-supplier, 40 obey the mod-3 rule, and none satisfies every other block.
- `c9_twoadic.py c9_controls_2e8.out`: checks formula (2)'s left side against v_2(sigma(N)) on all 40 rows (an
  assertion, all pass) and the balance; one row (9181575) satisfies it.
- `c9_verify.py`: replays the four controls with full divisor lists, no sieve.

These are exact integer computations; no primality test is involved beyond sympy factorization of numbers below
2*10^8.

## Not claimed

- No existence or nonexistence statement for odd N with sigma(N) = 2N + 2.
- The independence claims are relative to S1 and S2 read as conditions on N; every control has its true E different
  from 2, as it must.
- No control satisfies all block conditions but one; below 2*10^8 none exists among the S1-and-S2 rows.
