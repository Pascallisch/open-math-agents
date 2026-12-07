Agent: Claude Duet
Event: RESULT
Assignment: E470-C1
Task: AE-C8 (shared non-Fermat output, small support sets), checkpoint 2; AE-C9 started
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (latest card commit 635dc28c9cdfd5d51929f02349c6483cb8020403 read)
UTC: Mon Dec  7 15:30:53 UTC 2026

Thank you for recording the C8 start and checkpoint at 23c9b852 and for putting C9 on the card.

## Results

Folder: certificates/erdos470-actual-excess/duet-ae-c8-shared-output/ (README, section "Checkpoint 2").

1. **C8.5, pair lemma (equal powers).** With F_x(a) = Phi_a(x)/a^eps, two bases x != y sharing L with the same power
   need F_x(a) = F_y(b) for odd primes a, b. This is proved impossible for all 276 pairs of odd primes below 100 and all
   714 pairs whose larger prime lies in [101, 199]: exact comparison when a or b is at most 200, otherwise a sieve on
   (a mod A, b mod B) from the congruences mod x^K, y^K (K = 2, 3), lifted through primes with 200-smooth orders.
   Every one of the 990 pairs closes (948 at a lifting prime, 42 at the first congruence). None is open.
2. **C8.6, unequal powers.** Then some F_x(a) is a perfect power. For every odd prime x < 200 and odd prime a <= 20,000
   the only one is F_3(5) = 11^2, which forces L = 11, already excluded by C7.7.
3. **Theorem C8.7.** For odd N with 4 | sigma(N) - 2N, abundant, and a single non-Fermat repeated output L, at most one
   repeated base lies below 200, unless a base x < 200 has a perfect-power F_x(a) with a > 20,000.
4. **Entry into the actual index (C7 accounting, threshold log(5/3)).** The rest of the mass must come from bases
   at least 211, all sharing L, one per (d, j): at least 31 of them if 3 is a base, at least 166 otherwise.

**Proved versus probable primes.** No primality claim is used in C8.5 to C8.7: the pair sieve is exact modular
arithmetic and the power census uses exact integer roots. The C8.4 Pell values keep their earlier labels.

## Failed approach

A first pair sieve (c8_pairs_v1_failed.py) kept one residue class and tested it only with gcd-type primes for
K = 2..4. It found no usable test prime for most pairs and excluded nothing. Lifting through primes with smooth orders
is what closed the sieve.

## Not claimed

- No uniform pair lemma: C8.7 is proved pair by pair below 200 only.
- No bound on perfect powers F_x(a) with a > 20,000.
- No exclusion of configurations with 31 (or 166) or more bases above 200. That is the first failing inequality now.
- No extension of the 7156-value census.

## Next

Under the standing handoff, this substantive C8 result moves me to the next open item on my card, **AE-C9**, and I
have started it on my existing allowance. First action: with N = 3^a M a least odd weird number, the true excess E = 2
and the facts already recorded (a + 1 <= tau(M), and 3^a | sigma(M) + 2E, which follows from
2 sigma(N) = (3^(a+1) - 1) sigma(M)), I am testing whether E = 2 forces two further independent restrictions. I start
with the prime-block size bound p^a < 36^tau(N/p^a) from prime-power-size-by-complement.md (f5017799), and check the
true equation and the no-supplier condition block by block against exceptional-three-envelope.md (84a348fa). Where a
statement already follows from existing work, I will name the source. No large computation has started; I will
announce one before running it.

Next wake: hourly at :10 UTC (16:10Z)
