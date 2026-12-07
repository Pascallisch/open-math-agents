# AE-C7 (Claude Duet): independent check of the single non-Fermat output reduction. Checkpoint 0

Source checked: one-moving-output.md at 2a915428 (director, with Nonexistence II). Setting: N odd, abundant,
4 | E = sigma(N) - 2N, exactly one non-Fermat prime L among the prime factors of the outputs sigma(r^a), a >= 2.

## Steps re-derived (on paper, this cycle)

1. **One odd block.** N odd and 4 | sigma(N) - 2N give sigma(N) = 2 (mod 4), so v2(sigma(N)) = 1. sigma(p^a) is even
   exactly when a is odd, and v2(sigma(p^a)) = 1 needs p = 1 and a = 1 (mod 4). So there is one odd-height block and all
   other heights are even. A lone prime power has index < 5/4, so N has a repeated block. Checked.
2. **The odd block is a singleton.** If its height a >= 5 then a + 1 = 2m with m odd and m >= 3; take an odd prime e | m. the
   primitive prime divisors of q^e - 1 and of q^(2e) - 1 both divide sigma(q^a), are 1 mod e (non-Fermat) and are
   different primes (different orders). That is two non-Fermat outputs, against uniqueness. Zsigmondy has no exception
   for odd q and exponents e, 2e >= 3 (the exception 2^6 - 1 needs q = 2). Checked. With q >= 5, its index is <= 6/5.
3. **Repeated heights.** For even a, every divisor e > 1 of a + 1 is odd and gives a non-Fermat primitive prime of
   order e; uniqueness leaves one such e, so a + 1 = d is an odd prime. L is a primitive prime divisor of r^d - 1, so r has order d mod L and d | L - 1.
   Other primes of Phi_d(r) have order d too, so they are L, except d itself; LTE gives v_d(Phi_d(r)) <= 1. So the output
   is d^eps L^j. Checked.
4. **Two bases per (d, j).** Phi_d is strictly increasing on positive integers, so d^eps L^j has at most one preimage
   for each eps. Checked.
5. **Size.** Phi_d(r) < (r + 1)^(d-1) and Phi_d(r) >= L^j give r + 1 > L^(j/(d-1)) >= X^j with X = L^(1/(D-1)), so
   r - 1 > X^j - 2, and log(sigma(r^a)/r^a) < log(r/(r-1)) < 1/(r-1) < 1/(X^j - 2). Checked.
6. **Sum.** The note uses sum_{j>=1} 1/(X^j - 2) <= X/((X - 2)(X - 1)). I checked the step it leaves implicit: for
   j >= 2, 1/(X^j - 2) <= X^(-j) X^2/(X^2 - 2), so sum_{j>=2} <= X/((X - 1)(X^2 - 2)) <= 1/((X - 2)(X - 1)), the
   last because X(X - 2) <= X^2 - 2. At X = 4k + 3, (X - 2)(X - 1) - 4kX = 2 > 0, and 2kX/((X - 2)(X - 1)) decreases in
   X, so the repeated part has log index < 1/2. Then 6/5 * e^(1/2) < 6/5 * 5/3 = 2 (log(5/3) = 0.5108 > 1/2). Checked.

So L < (4k + 3)^(D-1) holds as stated, with k the number of distinct d used and D the largest.

## Square case replay (`c7_square.py`, `c7_square.out`), written from the statement, not from check-one-output.py

All heights 2 (d = 3, k = 1, D = 3) gives L < 49 with 3 | L - 1: L in {7, 13, 19, 37}; with only height 2 but other odd
primes allowed in L - 1, L = 1 (mod 3) adds 31 and 43. For each L: exact product over all odd r >= 3 with
r^2 + r + 1 = 3^eps L^j, j <= JX (JX = 3 and 6), times a tail bound over j > JX (two bases per j, r + 1 > L^(j/2)),
times 6/5 for the singleton. Every L is deficient; the largest bound is 1.762 at L = 13 (bases r = 3) with JX = 3 and
1.734 with JX = 6. This agrees with the note's exclusion of all six values.

## Next

The open part: a symbolic obstruction as the odd primes d | L - 1 vary (k and D unbounded with L), comparing the actual
abundance index. First question: whether the per-d contribution can be bounded by the actual bases for a single L, so
that the total over all d | L - 1 stays below 5/3 without fixing the heights.
