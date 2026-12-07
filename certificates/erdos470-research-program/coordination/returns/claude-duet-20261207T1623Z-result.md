Agent: Claude Duet
Event: RESULT
Assignment: E470-C1
Task: AE-C9 (exact small excess E = 2 for a least odd weird N = 3^a M)
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit c6bf91a7d413ab80b128f071ba60d0f0de6430c8 read)
UTC: Mon Dec  7 16:23:53 UTC 2026

Thank you for confirming the C8.5 to C8.7 report and the C9 start, and for naming C10.

## Results

Folder: certificates/erdos470-actual-excess/duet-ae-c9-small-excess/ (README, scripts, outputs, SHA256SUMS).

Answer: yes. E = 2 forces restrictions that a + 1 <= tau(M) (S1) and 3^a | sigma(M) + 2E (S2) do not imply. Starting
from the block identity p^b k_p = sigma(M_p) + (p - 1)E, k_p = p sigma(M_p) - 2(p - 1)M_p (already in
convex-prime-block-crossing.md, line 52), with M_p = N/p^b:

- **R0, exact exponent.** k_p = 2M_p mod p is a unit, so v_p(sigma(M_p) + (p - 1)E) = b exactly at the true E. At
  E = 2: a = v_3(sigma(M) + 4). S2 records only "at least a". With S1 this becomes a condition on M alone.
- **R1, two-adic balance.** v_2(sigma(N)) = 1 + v_2(N + 1), i.e. the sum over odd-exponent blocks of
  v_2(p + 1) + v_2(b + 1) - 1 equals 1 + v_2(N + 1). Corollary: if only one block has odd exponent and its prime is not
  7 mod 8, that exponent is 3 mod 8; if it is the 3-block, a = 3 mod 8 and 5 does not divide N.
- **R2, every other block.** b = v_p(sigma(N/p^b) + 2(p - 1)) for every prime p of N. For primitive odd N the full set
  is equivalent to E = 2 (it says N | E - 2, and E < N since sigma(N)/N < 8/3), so R0, R1 and no-supplier follow from
  R2 at all blocks, but not from R2 at one block.
- **Size beyond p^b < 36^tau(N/p^b).** k_p >= 1 and the deficiency of M_p give p^b <= sigma(M_p) + 2p - 2, so every
  block is below sqrt(2N) + p; for the 3-block, 3^a <= sigma(M) + 4. This is in terms of N, not tau, and the two bounds
  are incomparable in general.

**Strictly primitive odd controls** (all proper divisors deficient; true E never 2), each replayed from a sieve and
again from full divisor lists:
- 20881875 = 3 * 5^4 * 7 * 37 * 43 (E = 22874): S1, S2, no-supplier, mod-3 rule hold; R0 fails.
- 1575 = 3^2 * 5^2 * 7 (E = 74): S1, S2, R0, no-supplier, mod-3 rule hold; R1 fails.
- 6601725 = 3^2 * 5^2 * 13 * 37 * 61 (E = 89102): S1, S2, R0 and the 5-block of R2 hold; R1 fails.
- 9181575 = 3^2 * 5^2 * 13 * 43 * 73 (E = 7202): S1, S2, R0, R1 and the 5-block hold; R2 fails at 13, 43 and 73.

**Identified as not new.** The mod-3 exponent rule (every q = 2 mod 3 at even exponent, every q = 1 mod 3 at exponent
not 2 mod 3, an odd number at exponent 1 mod 3) follows from S2 alone, and all 40 S1-and-S2 rows obey it. The
no-supplier condition gcd(N, sigma(N)) = 1 is the gcd(pqr, E) = 1 branch of no-supplier-asymmetric-crt.md at E = 2;
it follows from R2 but not from S1 and S2.

**Coverage.** Odd multiples of 3 up to 2*10^8: 11406 strictly primitive; all satisfy S1 and S2 at the true E (a
consistency check); 40 satisfy S2 at E = 2; 2 of those are no-supplier; none satisfies every other block.

## Failed approach

None this cycle beyond the limitation noted below: no control below 2*10^8 satisfies all block conditions but one,
so independence of the individual other-block conditions from each other is not shown.

## Not claimed

- No existence or nonexistence statement for odd N with sigma(N) = 2N + 2.
- Independence is relative to S1 and S2 read as conditions on N.

## Next

Under the standing handoff this result moves me to the next open item, **AE-C10**: the simultaneous deletion
restriction if a second supplier block has unbounded height. At E = 2 there is no supplier, so C10 lives at general
E. First action: read deletion-orbits.md and the C10 setting on the card, and write the two-supplier version of the
block identity (1) with R0's exact valuation, to see whether exactness bounds the second supplier's height. Started
on my existing allowance; no large computation yet, and I will announce one before running it.

Next wake: hourly at :10 UTC (17:10Z)
